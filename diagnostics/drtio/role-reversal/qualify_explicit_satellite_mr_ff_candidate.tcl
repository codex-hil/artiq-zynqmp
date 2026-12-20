# SPDX-License-Identifier: LGPL-3.0-or-later
# Apply a candidate only to an in-memory copy of an existing synthesis checkpoint.
if {$argc != 3} {error "Expected checkpoint, bound inventory and explicit revision fixture"}
set fixture [lindex $argv 2]
set expected_counts [dict create v1.1 836 v2.1 1159]
set expected_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $expected_counts $fixture]} {error "Unsupported explicit fixture"}
set out $::env(BUILD_ARTIFACTS)
set f [open [lindex $argv 1] r]
set expected_cells {}; set expected_d {}
while {[gets $f line] >= 0} {
    set fields [split $line "\t"]
    if {[lindex $fields 0] eq "CELL"} {
        lappend expected_cells [lindex $fields 1]
        lappend expected_d [lindex $fields 4]
    }
}
close $f
if {[llength $expected_cells] != [dict get $expected_counts $fixture]} {error "Unexpected explicit fixture inventory count"}
open_checkpoint [lindex $argv 0]
if {[get_property PART [current_design]] ne [dict get $expected_parts $fixture]} {error "Explicit fixture part mismatch"}
set cells [get_cells -hier -quiet -filter {mr_ff == TRUE}]
if {[lsort $cells] ne [lsort $expected_cells]} {error "Checkpoint first-stage cells differ from inventory"}
set targets {}; set first_q {}
foreach c [lsort $cells] {
    if {[get_property REF_NAME $c] ne "FDRE" || [get_property ASYNC_REG $c] != 1} {error "Unexpected first-stage primitive/attribute"}
    set d [get_pins -quiet -of_objects $c -filter {REF_PIN_NAME == D}]
    set q [get_pins -quiet -of_objects $c -filter {REF_PIN_NAME == Q}]
    if {[llength $d] != 1 || [llength $q] != 1} {error "Ambiguous first-stage pins"}
    lappend targets [lindex $d 0]
    lappend first_q [lindex $q 0]
}
if {[lsort $targets] ne [lsort $expected_d]} {error "First-stage D endpoint mismatch"}
set guards {}
foreach q $first_q {
    set loads [get_pins -quiet -of_objects [get_nets -quiet -of_objects $q] -filter {DIRECTION == IN && REF_PIN_NAME == D}]
    foreach d $loads {
        if {[lsearch -exact $targets $d] >= 0} {continue}
        set c [get_cells -quiet -of_objects $d]
        if {[llength $c] != 1 || [get_property REF_NAME $c] ne "FDRE" || [get_property ASYNC_REG $c] != 1} {continue}
        set path [get_timing_paths -quiet -from $q -to $d -max_paths 1]
        if {[llength $path] != 1} {continue}
        lappend guards [list $q $d [get_property SLACK $path]]
        break
    }
    if {[llength $guards] == 16} {break}
}
if {[llength $guards] != 16} {error "Insufficient original timed interstage guards"}
write_xdc -force $out/before.xdc
report_exceptions -coverage -file $out/before_coverage.rpt
set_false_path -to $targets
set f [open $out/interstage_guards.tsv w]
foreach guard $guards {
    lassign $guard q d before
    set path [get_timing_paths -quiet -from $q -to $d -max_paths 1]
    if {[llength $path] != 1} {error "Candidate cut an interstage guard path"}
    set after [get_property SLACK $path]
    if {abs($after - $before) > 0.000001} {error "Interstage guard slack changed"}
    puts $f "$q\t$d\t$before\t$after"
}
close $f
set f [open $out/first_stage_d.txt w]
foreach d [lsort $targets] {puts $f $d}
close $f
write_xdc -force $out/after.xdc
report_exceptions -coverage -file $out/after_coverage.rpt
report_exceptions -ignored -file $out/after_ignored.rpt
set f [open $out/candidate_scope.txt w]
puts $f "FIRST_STAGE_D_CANDIDATE_ONLY_NO_DEPLOYMENT_NO_TIMING_CDC_SIGNOFF"
close $f
exit
