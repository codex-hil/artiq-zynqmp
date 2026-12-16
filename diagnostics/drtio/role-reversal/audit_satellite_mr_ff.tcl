# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only checkpoint inventory. No new exceptions, implementation or HW access.
if {$argc != 1} {error "Expected one hash-verified synthesis checkpoint"}
set checkpoint [lindex $argv 0]
if {![file isfile $checkpoint]} {error "Checkpoint absent"}
set out $::env(BUILD_ARTIFACTS)
open_checkpoint $checkpoint
set part [get_property PART [current_design]]
if {$part ni {xc7a100tfgg484-2 xc7a100tfgg484-3}} {error "Unexpected fixture part: $part"}
set f [open $out/mr_ff_inventory.tsv w]
puts $f "PART\t$part"
set flat [get_nets -quiet -filter {mr_ff == TRUE}]
set nets [get_nets -hier -quiet -filter {mr_ff == TRUE}]
set cells [get_cells -hier -quiet -filter {mr_ff == TRUE}]
puts $f "NET_COUNTS\t[llength $flat]\t[llength $nets]"
puts $f "CELL_COUNT\t[llength $cells]"
foreach c [lsort $cells] {
    set d [get_pins -quiet -of_objects $c -filter {REF_PIN_NAME == D}]
    set q [get_pins -quiet -of_objects $c -filter {REF_PIN_NAME == Q}]
    set clk [get_pins -quiet -of_objects $c -filter {REF_PIN_NAME == C}]
    puts $f "CELL\t$c\t[get_property REF_NAME $c]\t[get_property ASYNC_REG $c]\t$d\t$q\t$clk\t[get_clocks -quiet -of_objects $clk]"
}
foreach n [lsort $nets] {
    set drivers [get_pins -quiet -of_objects $n -filter {DIRECTION == OUT}]
    set loads [get_pins -quiet -of_objects $n -filter {DIRECTION == IN}]
    puts $f "NET\t$n\t$drivers\t$loads"
}
close $f
report_exceptions -coverage -file $out/original_exception_coverage.rpt
report_exceptions -ignored -file $out/original_exception_ignored.rpt
report_clocks -file $out/original_clocks.rpt
set f [open $out/audit_scope.txt w]
puts $f "READ_ONLY_INVENTORY_NO_EXCEPTION_ADDED_NO_TIMING_CDC_SIGNOFF"
close $f
exit
