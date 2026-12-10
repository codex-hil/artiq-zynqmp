# SPDX-License-Identifier: LGPL-3.0-or-later
# Isolated synthesis and read-only constraint audit; no implementation/bitstream/HW.
set_param general.maxThreads 4
set out $::env(BUILD_ARTIFACTS)
set part [string trim [read [set f [open fixture-part.txt r]]]]
close $f
if {$part ni {xc7a100t-fgg484-2 xc7a100t-fgg484-3}} {error "Unexpected fixture part"}
create_project -in_memory -part $part
set_property XPM_LIBRARIES {XPM_CDC XPM_MEMORY} [current_project]
foreach file [lsort [glob *.v]] {read_verilog $file}
read_xdc top.xdc
synth_design -top top -part $part
write_checkpoint -force $out/synth.dcp
report_utilization -file $out/utilization.rpt
report_timing_summary -file $out/timing_synth.rpt
report_clocks -file $out/clocks.rpt
report_cdc -details -file $out/cdc.rpt
set f [open $out/constraint_objects.txt w]
puts $f "PART $part"
puts $f "GTP_COUNT [llength [get_cells -hier -filter {REF_NAME == GTPE2_CHANNEL}]]"
foreach c [get_cells -hier -filter {REF_NAME == GTPE2_CHANNEL}] {
 puts $f "GTP $c LOC=[get_property LOC $c]"
 foreach p {GTPTXP GTPTXN GTPRXP GTPRXN RXOUTCLK TXOUTCLK} {
  set pin [get_pins $c/$p]
  puts $f "PIN $pin NET=[get_nets -of_objects $pin] CLOCK=[get_clocks -quiet -of_objects $pin]"
 }
}
foreach port [get_ports -regexp {sfp_.*}] {puts $f "PORT $port LOC=[get_property LOC $port]"}
set oldnets [get_nets -hier -quiet -filter {mr_ff == TRUE}]
set cells [get_cells -hier -quiet -filter {mr_ff == TRUE}]
puts $f "MR_FF_NET_COUNT [llength $oldnets]"
puts $f "MR_FF_CELL_COUNT [llength $cells]"
foreach c $cells {puts $f "MR_FF $c D=[get_pins -quiet $c/D]"}
close $f
set f [open $out/exception_report_status.txt w]
foreach option {summary coverage ignored} {
 if {[catch {report_exceptions -$option -file $out/exceptions_$option.rpt} err]} {puts $f "$option FAILED $err"} else {puts $f "$option WRITTEN"}
}
close $f
write_xdc -force $out/applied.xdc
set f [open $out/synthesis_done.txt w];puts $f "SYNTHESIS_ONLY_DONE NO_ROUTE_NO_BITSTREAM_NO_HARDWARE";close $f
exit
