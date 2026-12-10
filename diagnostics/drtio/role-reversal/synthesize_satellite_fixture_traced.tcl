# BEGIN OBSERVABILITY ONLY
proc stage_mark {text} {
    set line "[clock seconds]\t$text"
    puts stdout "SATELLITE_STAGE $line"
    flush stdout
    set f [open "$::env(BUILD_ARTIFACTS)/stages.tsv" a]
    puts $f $line
    close $f
}
# END OBSERVABILITY ONLY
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
stage_mark {BEGIN read_xdc}
read_xdc top.xdc
stage_mark {END read_xdc}
stage_mark {BEGIN synth_design}
synth_design -top top -part $part
stage_mark {END synth_design}
stage_mark {BEGIN write_checkpoint}
write_checkpoint -force $out/synth.dcp
stage_mark {END write_checkpoint}
stage_mark {BEGIN report_utilization}
report_utilization -file $out/utilization.rpt
stage_mark {END report_utilization}
stage_mark {BEGIN report_timing_summary}
report_timing_summary -file $out/timing_synth.rpt
stage_mark {END report_timing_summary}
stage_mark {BEGIN report_clocks}
report_clocks -file $out/clocks.rpt
stage_mark {END report_clocks}
stage_mark {BEGIN report_cdc}
report_cdc -details -file $out/cdc.rpt
stage_mark {END report_cdc}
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
stage_mark {BEGIN write_xdc}
write_xdc -force $out/applied.xdc
stage_mark {END write_xdc}
set f [open $out/synthesis_done.txt w];puts $f "SYNTHESIS_ONLY_DONE NO_ROUTE_NO_BITSTREAM_NO_HARDWARE";close $f
exit
