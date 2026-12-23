# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only structural/source-intent audit, not phase or placement qualification.
if {$argc != 4} {error "Expected checkpoint, target TSV, source-bound cell/RLOC census and fixture"}
lassign $argv rx_checkpoint rx_targetfile rx_expectedfile rx_fixture
set rx_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $rx_parts $rx_fixture]} {error "Unknown fixture"}
set rx_output $::env(BUILD_ARTIFACTS)
set rx_expected {}; set rx_expected_y {}
set rx_census [open $rx_expectedfile r]
while {[gets $rx_census rx_line] >= 0} {
    set rx_fields [split $rx_line "\t"]
    if {[llength $rx_fields] != 2} {error "Malformed source-bound census"}
    lassign $rx_fields rx_cell rx_rloc
    if {[dict exists $rx_expected $rx_cell] || ![regexp {^X[01]Y[0-9]+$} $rx_rloc]} {error "Invalid census entry"}
    dict set rx_expected $rx_cell $rx_rloc
    if {[regexp {^X0Y([0-9]+)$} $rx_rloc -> rx_y]} {lappend rx_expected_y $rx_y}
}
close $rx_census
if {[dict size $rx_expected] != 48 || [llength [lsort -unique $rx_expected_y]] != 24} {error "Expected bound48-cell/24-row full census"}
open_checkpoint $rx_checkpoint
if {[get_property PART [current_design]] ne [dict get $rx_parts $rx_fixture]} {error "Part mismatch"}
proc rx_exact_pin {name} {
    if {![regexp {^[A-Za-z0-9_/\[\].]+$} $name]} {error "Unsupported pin name"}
    set found [get_pins -hier -quiet -filter [format {NAME == "%s"} $name]]
    if {[llength $found] != 1 || [get_property NAME $found] ne $name} {error "Pin binding differs"}
    return $found
}
proc rx_attribute {object property} {
    if {[lsearch -exact [list_property $object] $property] < 0} {return ""}
    return [get_property $property $object]
}
set rx_input [open $rx_targetfile r]
set rx_report [open $rx_output/macro.tsv w]
set rx_count 0; set rx_cells {}; set rx_y_values {}
while {[gets $rx_input rx_line] >= 0} {
    set rx_fields [split $rx_line "\t"]
    if {[llength $rx_fields] != 2} {error "Malformed target row"}
    lassign $rx_fields rx_from rx_to
    set rx_source_pin [rx_exact_pin $rx_from]
    set rx_dest_pin [rx_exact_pin $rx_to]
    set rx_source [get_cells -quiet -of_objects $rx_source_pin]
    set rx_dest [get_cells -quiet -of_objects $rx_dest_pin]
    if {[llength $rx_source] != 1 || [llength $rx_dest] != 1} {error "Cell identity ambiguous"}
    if {[get_property REF_PIN_NAME $rx_source_pin] ne "C" || [get_property REF_PIN_NAME $rx_dest_pin] ne "D"} {error "Endpoint roles differ"}
    set rx_q [rx_exact_pin $rx_source/Q]
    set rx_dest_clock [rx_exact_pin $rx_dest/C]
    set rx_nets [get_nets -quiet -of_objects $rx_dest_pin]
    set rx_drivers [get_pins -quiet -of_objects $rx_nets -filter {DIRECTION == OUT}]
    puts $rx_report [join [list PAIR $rx_from $rx_to $rx_q $rx_nets $rx_drivers] "\t"]
    foreach rx_cell [list $rx_source $rx_dest] {
        set rx_row [list CELL $rx_cell]
        foreach rx_property {REF_NAME HU_SET RLOC LOC BEL ASYNC_REG DONT_TOUCH INIT} {
            lappend rx_row [rx_attribute $rx_cell $rx_property]
        }
        puts $rx_report [join $rx_row "\t"]
        foreach rx_pin [lsort [get_pins -quiet -of_objects $rx_cell]] {
            set rx_pin_nets [get_nets -quiet -of_objects $rx_pin]
            set rx_pin_drivers [get_pins -quiet -of_objects $rx_pin_nets -filter {DIRECTION == OUT}]
            set rx_driver_refs {}
            foreach rx_driver $rx_pin_drivers {
                lappend rx_driver_refs [get_property REF_NAME [get_cells -quiet -of_objects $rx_driver]]
            }
            puts $rx_report [join [list PIN $rx_cell $rx_pin [get_property REF_PIN_NAME $rx_pin] [get_property DIRECTION $rx_pin] $rx_pin_nets $rx_pin_drivers $rx_driver_refs] "\t"]
        }
        lappend rx_cells $rx_cell
    }
    puts $rx_report [join [list CLOCKS $rx_from [get_clocks -quiet -of_objects $rx_source_pin] $rx_dest_clock [get_clocks -quiet -of_objects $rx_dest_clock]] "\t"]
    if {[llength $rx_drivers] != 1 || $rx_drivers ne $rx_q} {error "Pair Q-to-D wiring differs"}
    foreach rx_cell [list $rx_source $rx_dest] {
        if {[get_property HU_SET $rx_cell] ne "drtio_rx_synchronizer"} {error "HU_SET differs"}
        if {![dict exists $rx_expected $rx_cell] || [get_property RLOC $rx_cell] ne [dict get $rx_expected $rx_cell]} {error "Cell/RLOC differs from exact generated source census"}
    }
    if {![regexp {^X0Y([0-9]+)$} [get_property RLOC $rx_source] -> rx_y]} {error "Source RLOC differs"}
    if {[get_property RLOC $rx_dest] ne "X1Y$rx_y"} {error "Destination relative Y differs"}
    lappend rx_y_values $rx_y
    incr rx_count
}
close $rx_input
set rx_macro_cells [get_cells -hier -quiet -filter {HU_SET == "drtio_rx_synchronizer"}]
puts $rx_report [join [list GROUP $rx_macro_cells] "\t"]
close $rx_report
if {$rx_count != 24 || [llength [lsort -unique $rx_cells]] != 48} {error "Expected24 distinct pairs/48 cells"}
if {[lsort $rx_cells] ne [lsort [dict keys $rx_expected]]} {error "Targets differ from bound full census"}
if {[lsort $rx_macro_cells] ne [lsort $rx_cells]} {error "Macro group membership differs"}
if {[lsort -integer $rx_y_values] ne [lsort -integer $rx_expected_y]} {error "Relative row census differs from generated source"}
set rx_report [open $rx_output/scope.txt w]
puts $rx_report "READ_ONLY_24_RX_MACRO_PAIRS_SOURCE_BOUND_FULL_CENSUS_NOT_PLACED_ROUTED_PHASE_OR_CDC_QUALIFICATION_NO_HARDWARE"
close $rx_report
exit
