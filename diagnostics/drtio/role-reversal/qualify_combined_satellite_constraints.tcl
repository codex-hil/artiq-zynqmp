# SPDX-License-Identifier: LGPL-3.0-or-later
# In-memory constraint reload qualification; no implementation or hardware access.
if {$argc != 4} {error "Expected checkpoint, inventory, guard TSV and fixture"}
lassign $argv checkpoint inventory guardfile fixture
set expected_counts [dict create v1.1 836 v2.1 1159]
set expected_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $expected_counts $fixture]} {error "Unsupported fixture"}
set out $::env(BUILD_ARTIFACTS)
set f [open $inventory r]; set expected_cells {}; set expected_d {}
while {[gets $f line] >= 0} {
    set fields [split $line "\t"]
    if {[lindex $fields 0] eq "CELL"} {
        lappend expected_cells [lindex $fields 1]
        lappend expected_d [lindex $fields 4]
    }
}
close $f
if {[llength $expected_cells] != [dict get $expected_counts $fixture]} {error "Inventory count mismatch"}
set f [open $guardfile r]; set guards {}
while {[gets $f line] >= 0} {
    set fields [split $line "\t"]
    if {[llength $fields] != 4} {error "Malformed guard"}
    lassign $fields q d before after
    if {abs($before-$after) > 0.000001} {error "Input guard was not preserved"}
    if {[lsearch -exact $expected_d $d] >= 0} {error "Guard is a first-D endpoint"}
    lappend guards [list $q $d $before]
}
close $f
if {[llength $guards] != 16} {error "Expected 16 bound interstage guards"}
proc clock_signature {} {
    set result {}
    foreach c [lsort [get_clocks]] {
        lappend result [list $c [get_property PERIOD $c] [get_property IS_GENERATED $c] [get_property MASTER_CLOCK $c] [get_property SOURCE_PINS $c]]
    }
    if {![llength $result]} {error "No clocks in constrained design"}
    return $result
}
proc check_guards {guards path} {
    set f [open $path w]
    foreach guard $guards {
        lassign $guard q d original
        set timing [get_timing_paths -quiet -from $q -to $d -max_paths 1]
        if {[llength $timing] != 1} {error "Missing timed interstage path: $q -> $d"}
        set actual [get_property SLACK $timing]
        if {abs($actual-$original) > 0.000001} {error "Interstage slack changed: $q -> $d"}
        puts $f "$q\t$d\t$original\t$actual"
    }
    close $f
}
proc clear_constraints {} {
    reset_timing -invalid
    if {[llength [get_clocks -quiet]] != 0} {error "Clocks survived timing reset"}
}
open_checkpoint $checkpoint
if {[get_property PART [current_design]] ne [dict get $expected_parts $fixture]} {error "Part mismatch"}
set cells [get_cells -hier -quiet -filter {mr_ff == TRUE}]
if {[lsort $cells] ne [lsort $expected_cells]} {error "Checkpoint inventory mismatch"}
foreach c $cells {
    if {[get_property REF_NAME $c] ne "FDRE" || [get_property ASYNC_REG $c] != 1} {error "First-stage primitive mismatch"}
}
set signature [clock_signature]
check_guards $guards $out/original_guards.tsv
write_xdc -force $out/original_loaded.xdc
clear_constraints
read_xdc original.xdc
if {[clock_signature] ne $signature} {error "Original reload changed clock properties"}
check_guards $guards $out/reloaded_original_guards.tsv
write_xdc -force $out/reloaded_original.xdc
clear_constraints
read_xdc candidate.xdc
if {[clock_signature] ne $signature} {error "Combined candidate changed clock properties"}
check_guards $guards $out/combined_guards.tsv
write_xdc -force $out/combined_loaded.xdc
report_exceptions -coverage -file $out/combined_coverage.rpt
report_exceptions -ignored -file $out/combined_ignored.rpt
report_clocks -file $out/combined_clocks.rpt
report_timing_summary -file $out/combined_timing.rpt
report_cdc -file $out/combined_cdc.rpt
write_checkpoint -force $out/candidate_synth.dcp
set f [open $out/clock_signature.tsv w]
foreach row $signature {puts $f [join $row "\t"]}
close $f
set f [open $out/scope.txt w]
puts $f "COMBINED_CONSTRAINT_CANDIDATE_ONLY_NO_ROUTE_NO_BITSTREAM_NO_HARDWARE"
close $f
exit
