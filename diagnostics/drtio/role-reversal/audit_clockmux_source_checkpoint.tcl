# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only new-source baseline. Prior guard names bind endpoints, not old slack.
if {$argc != 4} {error "Expected checkpoint, inventory, prior guard TSV, fixture"}
lassign $argv checkpoint inventory guardfile fixture
set expected_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
set expected_counts [dict create v1.1 836 v2.1 1159]
if {![dict exists $expected_parts $fixture]} {error "Unsupported fixture"}
set out $::env(BUILD_ARTIFACTS)
open_checkpoint $checkpoint
if {[get_property PART [current_design]] ne [dict get $expected_parts $fixture]} {error "Part mismatch"}
set f [open $inventory r]; set expected {}; set first_d {}
while {[gets $f line] >= 0} {
    set fields [split $line "\t"]
    if {[lindex $fields 0] eq "CELL"} {
        lappend expected [lindex $fields 1]
        lappend first_d [lindex $fields 4]
    }
}
close $f
set actual [get_cells -hier -quiet -filter {mr_ff == TRUE}]
if {[llength $expected] != [dict get $expected_counts $fixture] || [lsort $actual] ne [lsort $expected]} {error "First-stage inventory differs"}
foreach c $actual {
    if {[get_property REF_NAME $c] ne "FDRE" || [get_property ASYNC_REG $c] != 1} {error "First-stage attributes differ"}
    if {[lsearch -exact $first_d $c/D] < 0} {error "First-stage D endpoint differs"}
}
set f [open $out/fresh_guards.tsv w]; set input [open $guardfile r]; set n 0
while {[gets $input line] >= 0} {
    set fields [split $line "\t"]
    if {[llength $fields] != 4} {error "Malformed prior guard"}
    lassign $fields q d old_before old_after
    if {[lsearch -exact $first_d $d] >= 0} {error "Guard is a first-D endpoint"}
    set paths [get_timing_paths -quiet -from $q -to $d -max_paths 1]
    if {[llength $paths] != 1} {error "Missing new-source timed guard"}
    set slack [get_property SLACK $paths]
    puts $f "$q\t$d\t$slack\t$slack"
    incr n
}
close $input; close $f
if {$n != 16} {error "Expected 16 guards"}
set mux [get_cells -hier -quiet -filter {NAME == "BUFGMUX"}]
if {[llength $mux] != 1 || [get_property REF_NAME $mux] ne "BUFGCTRL"} {error "Mux binding differs"}
set f [open $out/mux_pins.tsv w]
foreach name {CE0 CE1 S0 S1 IGNORE0 IGNORE1 I0 I1 O} {
    set pin [get_pins -quiet $mux/$name]
    if {[llength $pin] != 1} {error "Missing mux pin"}
    set nets [get_nets -quiet -of_objects $pin]
    set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
    set refs {}
    foreach driver $drivers {lappend refs [get_property REF_NAME [get_cells -quiet -of_objects $driver]]}
    puts $f [join [list $name $pin $nets $drivers $refs] "\t"]
    if {$name in {CE0 CE1} && $refs ne "VCC"} {error "CE not tied high"}
    if {$name in {IGNORE0 IGNORE1} && $refs ne "GND"} {error "IGNORE not tied low"}
    if {$name in {S0 S1} && $refs ne "FDRE"} {error "S not driven by select register"}
}
foreach prop {IS_S0_INVERTED IS_S1_INVERTED} {puts $f [join [list PROPERTY $prop [get_property $prop $mux]] "\t"]}
close $f
set f [open $out/clock_signature.tsv w]
foreach c [lsort [get_clocks]] {
    puts $f [join [list $c [get_property PERIOD $c] [get_property IS_GENERATED $c] [get_property MASTER_CLOCK $c] [get_property SOURCE_PINS $c]] "\t"]
}
close $f
write_xdc -force $out/loaded.xdc
check_timing -verbose -file $out/check_timing.rpt
report_cdc -details -all_checks_per_endpoint -no_waiver -file $out/cdc_details.rpt
set f [open $out/scope.txt w]
puts $f "READ_ONLY_NEW_SOURCE_BASELINE_NO_CONSTRAINT_CHANGE_NO_ROUTE_NO_HARDWARE"
close $f
exit
