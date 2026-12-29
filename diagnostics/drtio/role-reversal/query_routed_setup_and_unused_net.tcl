# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only actual failing setup paths and exact RTSTAT-10 net; no waivers.
if {$argc != 3} {error "Expected routed checkpoint, exact warning net and fixture"}
lassign $argv diag_checkpoint diag_netname diag_fixture
set diag_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $diag_parts $diag_fixture] || ![regexp {^[A-Za-z0-9_]+$} $diag_netname]} {error "Invalid query binding"}
set diag_out $::env(BUILD_ARTIFACTS)
open_checkpoint $diag_checkpoint
if {[get_property PART [current_design]] ne [dict get $diag_parts $diag_fixture]} {error "Part mismatch"}
proc diag_property {object name} {
    if {[lsearch -exact [list_property $object] $name] < 0} {return ""}
    return [get_property $name $object]
}
proc diag_cell {f cell role} {
    set row [list CELL $role $cell]
    foreach prop {REF_NAME ASYNC_REG DONT_TOUCH mr_ff LOC BEL} {lappend row [diag_property $cell $prop]}
    if {[string match FD* [get_property REF_NAME $cell]]} {lappend row [diag_property $cell INIT]} else {lappend row ""}
    puts $f [join $row "\t"]
    foreach pin [lsort [get_pins -quiet -of_objects $cell]] {
        set nets [get_nets -quiet -of_objects $pin]
        set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
        puts $f [join [list PIN $role $pin [get_property REF_PIN_NAME $pin] $nets $drivers [get_clocks -quiet -of_objects $pin]] "\t"]
    }
}
set diag_net [get_nets -hier -quiet -filter [format {NAME == "%s"} $diag_netname]]
if {[llength $diag_net] != 1} {error "Warning net identity differs"}
set diag_segments [get_nets -segments -quiet $diag_netname]
set diag_drivers [get_pins -quiet -of_objects $diag_segments -filter {DIRECTION == OUT}]
set diag_loads [get_pins -quiet -of_objects $diag_segments -filter {DIRECTION == IN}]
set diag_ports [get_ports -quiet -of_objects $diag_segments]
set diag_f [open $diag_out/unused_net.tsv w]
puts $diag_f [join [list NET $diag_netname $diag_segments $diag_drivers $diag_loads $diag_ports] "\t"]
foreach diag_driver $diag_drivers {
    foreach diag_owner [get_cells -quiet -of_objects $diag_driver] {
        diag_cell $diag_f $diag_owner TARGET_DRIVER
        set diag_d [get_pins -quiet $diag_owner/D]
        set diag_previous [get_pins -quiet -of_objects [get_nets -quiet -of_objects $diag_d] -filter {DIRECTION == OUT}]
        foreach diag_cell [get_cells -quiet -of_objects $diag_previous] {diag_cell $diag_f $diag_cell PREVIOUS_STAGE}
    }
}
close $diag_f
set diag_paths [get_timing_paths -delay_type max -slack_lesser_than 0 -max_paths 100 -nworst 1]
set diag_f [open $diag_out/failing_setup_paths.tsv w]
foreach diag_path $diag_paths {
    set diag_row [list PATH]
    foreach diag_prop {STARTPOINT_PIN ENDPOINT_PIN STARTPOINT_CLOCK ENDPOINT_CLOCK SLACK REQUIREMENT DATAPATH_DELAY} {
        lappend diag_row [diag_property $diag_path $diag_prop]
    }
    puts $diag_f [join $diag_row "\t"]
}
close $diag_f
if {[llength $diag_paths] >= 100} {error "Path census reached cap, completeness unqualified"}
report_timing -delay_type max -slack_lesser_than 0 -max_paths 100 -nworst 1 -path_type full_clock_expanded -file $diag_out/failing_setup_details.rpt
set diag_f [open $diag_out/scope.txt w]
puts $diag_f "READ_ONLY_ROUTED_NEGATIVE_SETUP_AND_EXACT_WARNING_NET_NO_VALUE_ALIAS_OR_SAFETY_INFERENCE_NO_HARDWARE"
close $diag_f
exit
