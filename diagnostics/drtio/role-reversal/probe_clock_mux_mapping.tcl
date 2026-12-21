# SPDX-License-Identifier: LGPL-3.0-or-later
# Isolated Artix7 primitive mapping comparison; no physical board selection.
set out $::env(BUILD_ARTIFACTS)
set_param general.maxThreads 1
foreach variant {BUFGMUX BUFGMUX_CTRL} {
    create_project -in_memory -part xc7a100tfgg484-2
    read_verilog top_$variant.v
    read_xdc clocks.xdc
    synth_design -top top -part xc7a100tfgg484-2
    set mux [get_cells -hier -quiet -filter {REF_NAME == BUFGCTRL}]
    if {[llength $mux] != 1} {error "Expected one clock mux primitive"}
    set f [open $out/$variant-mapping.tsv w]
    puts $f "CELL\t$mux\t[get_property REF_NAME $mux]"
    foreach prop {IS_CE0_INVERTED IS_CE1_INVERTED IS_S0_INVERTED IS_S1_INVERTED INIT_OUT PRESELECT_I0 PRESELECT_I1} {
        if {[lsearch -exact [list_property $mux] $prop] >= 0} {puts $f "PROPERTY\t$prop\t[get_property $prop $mux]"}
    }
    foreach name {I0 I1 CE0 CE1 S0 S1 IGNORE0 IGNORE1 O} {
        set pin [get_pins -quiet -of_objects $mux -filter [format {REF_PIN_NAME == %s} $name]]
        if {[llength $pin] != 1} {error "Missing clock-mux pin"}
        set nets [get_nets -quiet -of_objects $pin]
        set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
        set driver_cells [get_cells -quiet -of_objects $drivers]
        if {[llength $driver_cells]} {set kinds [get_property REF_NAME $driver_cells]} else {set kinds INPUT_PORT_OR_NO_CELL_DRIVER}
        puts $f "PIN\t$name\t$nets\t$drivers\t$kinds"
    }
    close $f
    report_cdc -details -all_checks_per_endpoint -no_waiver -file $out/$variant-cdc.rpt
    write_checkpoint -force $out/$variant.dcp
    close_project
}
set f [open $out/scope.txt w]
puts $f "ISOLATED_PRIMITIVE_MAPPING_ONLY_NO_FULL_FIXTURE_OR_HARDWARE"
close $f
exit
