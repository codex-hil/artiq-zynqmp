# SPDX-License-Identifier: LGPL-3.0-or-later
# Separate derived checkpoints only; no routing, bitstream, or hardware access.
if {$argc != 4} {error "Expected checkpoint, exact macro census, pair targets and fixture"}
lassign $argv place_checkpoint place_census place_targets place_fixture
set place_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $place_parts $place_fixture]} {error "Unknown fixture"}
set place_out $::env(BUILD_ARTIFACTS)
set place_expected {}
set place_f [open $place_census r]
while {[gets $place_f place_line] >= 0} {
    lassign [split $place_line "\t"] place_cell place_rloc
    if {![regexp {^FD_[0-9]+$} $place_cell] || ![regexp {^X[01]Y[0-9]+$} $place_rloc] || [dict exists $place_expected $place_cell]} {error "Invalid census"}
    dict set place_expected $place_cell $place_rloc
}
close $place_f
if {[dict size $place_expected] != 48} {error "Expected exact48-cell census"}
set place_pairs {}
set place_f [open $place_targets r]
while {[gets $place_f place_line] >= 0} {
    set place_fields [split $place_line "\t"]
    if {[llength $place_fields] != 2} {error "Invalid pair"}
    lappend place_pairs $place_fields
}
close $place_f
if {[llength $place_pairs] != 24} {error "Expected24 pairs"}
proc place_property {cell name} {
    if {[lsearch -exact [list_property $cell] $name] < 0} {return ""}
    return [get_property $name $cell]
}
proc place_clock_signature {path} {
    set signature {}; set f [open $path w]
    foreach c [lsort [get_clocks]] {
        set row [list $c [get_property PERIOD $c] [get_property IS_GENERATED $c] [get_property MASTER_CLOCK $c] [get_property SOURCE_PINS $c]]
        lappend signature $row; puts $f [join $row "\t"]
    }
    close $f
    if {![llength $signature]} {error "No clocks"}
    return $signature
}
proc place_macro_snapshot {phase expected pairs require_placed path} {
    set f [open $path w]; set errors {}
    set actual [get_cells -hier -quiet -filter {HU_SET == "drtio_rx_synchronizer"}]
    puts $f [join [list GROUP $phase $actual] "\t"]
    if {[lsort $actual] ne [lsort [dict keys $expected]]} {lappend errors "Macro group changed"}
    foreach name [lsort [dict keys $expected]] {
        set cell [get_cells -hier -quiet -filter [format {NAME == "%s"} $name]]
        if {[llength $cell] != 1} {puts $f [join [list MISSING $phase $name] "\t"]; lappend errors "Missing $name"; continue}
        set row [list CELL $phase $name]
        foreach property {REF_NAME HU_SET RLOC LOC BEL IS_LOC_FIXED IS_BEL_FIXED INIT} {lappend row [place_property $cell $property]}
        puts $f [join $row "\t"]
        if {[get_property REF_NAME $cell] ne "FDRE" || [get_property RLOC $cell] ne [dict get $expected $name]} {lappend errors "Cell/RLOC changed: $name"}
        if {$require_placed && ([get_property LOC $cell] eq "" || [get_property BEL $cell] eq "")} {lappend errors "Unplaced $name"}
        foreach pin [lsort [get_pins -quiet -of_objects $cell]] {
            set nets [get_nets -quiet -of_objects $pin]
            set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
            set refs {}
            foreach driver $drivers {lappend refs [get_property REF_NAME [get_cells -quiet -of_objects $driver]]}
            puts $f [join [list PIN $phase $name $pin [get_property REF_PIN_NAME $pin] $nets $drivers $refs] "\t"]
            set control [get_property REF_PIN_NAME $pin]
            if {($control eq "CE" && $refs ne "VCC") || ($control eq "R" && $refs ne "GND")} {lappend errors "Control changed: $pin"}
        }
        set c [get_pins -quiet $name/C]
        puts $f [join [list CLOCKS $phase $name [get_clocks -quiet -of_objects $c]] "\t"]
    }
    foreach pair $pairs {
        lassign $pair source_c dest_d
        set source [string range $source_c 0 end-2]
        set drivers [get_pins -quiet -of_objects [get_nets -quiet -of_objects [get_pins -quiet $dest_d]] -filter {DIRECTION == OUT}]
        puts $f [join [list PAIR $phase $source_c $dest_d $drivers] "\t"]
        if {$drivers ne "$source/Q"} {lappend errors "Q-D changed: $source_c -> $dest_d"}
    }
    close $f
    if {[llength $errors]} {error [join $errors "; "]}
}
proc place_stage {name command} {
    global place_out
    set f [open $place_out/stages.tsv a]
    puts $f "$name\tSTART\t[clock seconds]"; close $f
    if {[catch {uplevel 1 $command} message options]} {
        set f [open $place_out/stages.tsv a]; puts $f "$name\tFAILED\t[clock seconds]"; close $f
        puts stderr [dict get $options -errorinfo]
        return -options $options $message
    }
    set f [open $place_out/stages.tsv a]; puts $f "$name\tDONE\t[clock seconds]"; close $f
}
set_param general.maxThreads 4
place_stage open [list open_checkpoint $place_checkpoint]
if {[get_property PART [current_design]] ne [dict get $place_parts $place_fixture]} {error "Part mismatch"}
set place_signature [place_clock_signature $place_out/before_clocks.tsv]
place_macro_snapshot before $place_expected $place_pairs 0 $place_out/before_macro.tsv
write_xdc -force $place_out/before.xdc
report_drc -file $place_out/before_drc.rpt
place_stage optimize {opt_design}
write_checkpoint -force $place_out/optimized.dcp
place_macro_snapshot optimized $place_expected $place_pairs 0 $place_out/optimized_macro.tsv
if {[place_clock_signature $place_out/optimized_clocks.tsv] ne $place_signature} {error "Clock signature changed after optimization"}
place_stage place {place_design}
write_checkpoint -force $place_out/placed.dcp
place_macro_snapshot placed $place_expected $place_pairs 1 $place_out/placed_macro.tsv
if {[place_clock_signature $place_out/placed_clocks.tsv] ne $place_signature} {error "Clock signature changed after placement"}
write_xdc -force $place_out/placed.xdc
report_drc -file $place_out/placed_drc.rpt
report_timing_summary -file $place_out/placed_timing.rpt
check_timing -verbose -file $place_out/check_timing.rpt
report_utilization -file $place_out/placed_utilization.rpt
report_exceptions -coverage -file $place_out/placed_exception_coverage.rpt
report_exceptions -ignored -file $place_out/placed_exceptions_ignored.rpt
report_cdc -details -all_checks_per_endpoint -no_waiver -file $place_out/placed_cdc.rpt
set place_f [open $place_out/scope.txt w]
puts $place_f "PLACEMENT_DIAGNOSTIC_COPIES_ONLY_NO_ROUTE_NO_BITSTREAM_NO_HARDWARE_NO_CDC_PHASE_SIGNOFF"
close $place_f
exit
