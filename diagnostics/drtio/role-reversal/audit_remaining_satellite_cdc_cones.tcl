# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only bounded cones of exact CDC report endpoints; never query BRAM contents.
if {$argc != 3} {error "Expected checkpoint, target TSV and fixture"}
lassign $argv checkpoint targetfile fixture
set expected_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
set expected_counts [dict create v1.1 5 v2.1 6]
if {![dict exists $expected_parts $fixture]} {error "Unsupported fixture"}
set out $::env(BUILD_ARTIFACTS)
open_checkpoint $checkpoint
if {[get_property PART [current_design]] ne [dict get $expected_parts $fixture]} {error "Fixture part mismatch"}
proc property_if_present {object name} {
    if {[lsearch -exact [list_property $object] $name] < 0} {return ""}
    return [get_property $name $object]
}
proc exact_pin {name} {
    if {![regexp {^[A-Za-z0-9_/\[\].]+$} $name]} {error "Unsupported report pin name"}
    set pins [get_pins -hier -quiet -filter [format {NAME == "%s"} $name]]
    if {[llength $pins] != 1 || [get_property NAME $pins] ne $name} {error "Pin binding mismatch: $name"}
    return $pins
}
proc dump_cell {f target role cell} {
    set row [list CELL $target $role $cell [get_property REF_NAME $cell]]
    foreach prop {ASYNC_REG DONT_TOUCH HU_SET RLOC LOC BEL} {lappend row [property_if_present $cell $prop]}
    # INIT only for combinational LUTs in the bounded control cone, not memory.
    if {[string match LUT* [get_property REF_NAME $cell]]} {lappend row [property_if_present $cell INIT]} else {lappend row ""}
    puts $f [join $row "\t"]
    foreach pin [lsort [get_pins -quiet -of_objects $cell]] {
        set nets [get_nets -quiet -of_objects $pin]
        set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
        puts $f [join [list PIN $target $role $pin [get_property REF_PIN_NAME $pin] [get_property DIRECTION $pin] $nets $drivers [get_clocks -quiet -of_objects $pin]] "\t"]
    }
}
set f [open $out/control_cones.tsv w]
set in [open $targetfile r]
set n 0
while {[gets $in line] >= 0} {
    set fields [split $line "\t"]
    if {[llength $fields] != 3} {error "Malformed endpoint row"}
    lassign $fields rule source destination
    if {$rule ni {CDC-10 CDC-13}} {error "Unexpected endpoint class"}
    set from [exact_pin $source]; set to [exact_pin $destination]
    puts $f [join [list TARGET $n $rule $source $destination] "\t"]
    foreach cell [get_cells -quiet -of_objects $from] {dump_cell $f $n SOURCE $cell}
    foreach cell [get_cells -quiet -of_objects $to] {dump_cell $f $n DESTINATION $cell}
    set cone [lsort -unique [all_fanin -flat -only_cells -levels 4 -to $to]]
    if {[llength $cone] > 128} {error "Control cone exceeds bounded scope"}
    foreach cell $cone {dump_cell $f $n FANIN $cell}
    set start [all_fanin -flat -startpoints_only -to $to]
    if {[llength $start] > 256} {error "Too many control cone startpoints"}
    puts $f [join [list STARTPOINTS $n $start] "\t"]
    incr n
}
close $in
close $f
if {$n != [dict get $expected_counts $fixture]} {error "Endpoint count mismatch"}
set f [open $out/scope.txt w]
puts $f "READ_ONLY_BOUND_CONTROL_CDC_CONES_NO_WAIVERS_NO_HARDWARE"
close $f
exit
