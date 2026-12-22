# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only export of the selected clock primitive, including default overrides.
if {$argc != 2} {error "Expected v11 and v21 checkpoints"}
set out $::env(BUILD_ARTIFACTS)
foreach tag {v11 v21} checkpoint $argv part {xc7a100tfgg484-2 xc7a100tfgg484-3} {
    open_checkpoint $checkpoint
    if {[get_property PART [current_design]] ne $part} {error "Part mismatch"}
    set mux [get_cells -hier -quiet -filter {NAME == "BUFGMUX"}]
    if {[llength $mux] != 1 || [get_property REF_NAME $mux] ne "BUFGCTRL"} {error "Unexpected primitive"}
    report_property -all $mux -file $out/${tag}_properties.rpt
    # Standalone override flag confirmed by S10 help; explicit file follows vendor generator.
    set command [list write_verilog -force -mode funcsim -cell $mux -write_all_overrides -file $out/${tag}_mux.v]
    puts "SELECTED_PRIMITIVE_EXPORT_COMMAND: $command"
    if {[catch {{*}$command} message options]} {
        puts stderr [dict get $options -errorinfo]
        return -options $options $message
    }
    close_design
}
set f [open $out/scope.txt w]
puts $f "READ_ONLY_SELECTED_CLOCK_PRIMITIVE_EXPORT_DEFAULTS_NO_ROUTE_NO_HARDWARE"
close $f
exit
