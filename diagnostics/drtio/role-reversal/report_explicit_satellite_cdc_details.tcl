# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only actual candidate checkpoint diagnostics; no waivers/constraint changes.
if {$argc != 2} {error "Expected checkpoint and revision fixture"}
lassign $argv checkpoint fixture
set expected_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $expected_parts $fixture]} {error "Unsupported fixture"}
set out $::env(BUILD_ARTIFACTS)
open_checkpoint $checkpoint
if {[get_property PART [current_design]] ne [dict get $expected_parts $fixture]} {error "Fixture part mismatch"}
check_timing -verbose -file $out/check_timing.rpt
report_cdc -details -all_checks_per_endpoint -no_waiver -file $out/cdc_details.rpt
report_cdc -summary -no_waiver -file $out/cdc_summary.rpt
report_clocks -file $out/clocks.rpt
write_xdc -force $out/loaded_candidate.xdc
set f [open $out/scope.txt w]
puts $f "READ_ONLY_DETAILED_CDC_NO_WAIVERS_NO_HARDWARE"
close $f
exit
