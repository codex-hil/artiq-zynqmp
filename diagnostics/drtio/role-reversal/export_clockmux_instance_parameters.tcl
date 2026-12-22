# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only query. A leaf-as-root export omits instance parameter overrides.
if {$argc != 2} {error "Expected v11 and v21 checkpoints"}
set mux_output_dir $::env(BUILD_ARTIFACTS)
foreach mux_tag {v11 v21} mux_checkpoint $argv mux_part {xc7a100tfgg484-2 xc7a100tfgg484-3} {
    open_checkpoint $mux_checkpoint
    if {[get_property PART [current_design]] ne $mux_part} {error "Part mismatch"}
    set mux_cell [get_cells -hier -quiet -filter {NAME == "BUFGMUX"}]
    if {[llength $mux_cell] != 1 || [get_property REF_NAME $mux_cell] ne "BUFGCTRL"} {error "Unexpected primitive"}
    set mux_temporary [file join [pwd] ${mux_tag}_temporary_stripped_netlist.v]
    if {[file exists $mux_temporary]} {error "Temporary output already exists"}
    # Strip LUT/RAM contents; this intermediate is never a simulation/signoff model.
    set mux_export_command [list write_verilog -force -mode funcsim -write_all_overrides -logic_function_stripped -file $mux_temporary]
    puts "STRIPPED_TEMPORARY_EXPORT_COMMAND: $mux_export_command"
    if {[catch {{*}$mux_export_command} mux_message mux_options]} {
        puts stderr [dict get $mux_options -errorinfo]
        return -options $mux_options $mux_message
    }
    set mux_file [open $mux_temporary r]; set mux_text [read $mux_file]; close $mux_file
    # Data-only extraction: no eval/source of generated text.
    set mux_pattern {\mBUFGCTRL\M\s*#\([^;]*\)\s+BUFGMUX\s*\([^;]*\);}
    set mux_matches [regexp -all -inline $mux_pattern $mux_text]
    if {[llength $mux_matches] != 1} {error "Expected exactly one bound BUFGMUX instance block"}
    set mux_file [open $mux_output_dir/${mux_tag}_instance.v w]
    puts $mux_file [lindex $mux_matches 0]
    close $mux_file
    file delete $mux_temporary
    close_design
}
set mux_file [open $mux_output_dir/scope.txt w]
puts $mux_file "READ_ONLY_BOUND_CLOCK_INSTANCE_PARAMETERS_STRIPPED_TEMPORARY_NOT_FUNCTIONAL_MODEL_NO_HARDWARE"
close $mux_file
exit
