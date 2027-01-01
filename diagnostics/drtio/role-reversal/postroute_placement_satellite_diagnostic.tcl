# SPDX-License-Identifier: LGPL-3.0-or-later
# One post-route placement-only optimization on a derived routed copy.
if {$argc != 4} {error "Expected routed checkpoint, macro census, pair targets and fixture"}
lassign $argv route_checkpoint route_census route_targets route_fixture
set route_parts [dict create v1.1 xc7a100tfgg484-2 v2.1 xc7a100tfgg484-3]
if {![dict exists $route_parts $route_fixture]} {error "Unknown fixture"}
set route_out $::env(BUILD_ARTIFACTS)
source checkpoint_macro_helpers.tcl
set route_expected {}
set route_f [open $route_census r]
while {[gets $route_f route_line] >= 0} {
    set route_fields [split $route_line "\t"]
    if {[llength $route_fields] != 2} {error "Malformed census"}
    lassign $route_fields route_cell route_rloc
    if {![regexp {^FD_[0-9]+$} $route_cell] || ![regexp {^X[01]Y[0-9]+$} $route_rloc] || [dict exists $route_expected $route_cell]} {error "Invalid census"}
    dict set route_expected $route_cell $route_rloc
}
close $route_f
if {[dict size $route_expected] != 48} {error "Expected48-cell census"}
set route_pairs {}; set route_f [open $route_targets r]
while {[gets $route_f route_line] >= 0} {
    set route_fields [split $route_line "\t"]
    if {[llength $route_fields] != 2} {error "Malformed pair"}
    lappend route_pairs $route_fields
}
close $route_f
if {[llength $route_pairs] != 24} {error "Expected24 pairs"}
proc route_stage {name command} {
    global route_out
    set f [open $route_out/stages.tsv a]; puts $f "$name\tSTART\t[clock seconds]"; close $f
    if {[catch {uplevel 1 $command} message options]} {
        set f [open $route_out/stages.tsv a]; puts $f "$name\tFAILED\t[clock seconds]"; close $f
        puts stderr [dict get $options -errorinfo]
        return -options $options $message
    }
    set f [open $route_out/stages.tsv a]; puts $f "$name\tDONE\t[clock seconds]"; close $f
}
set_param general.maxThreads 4
route_stage open [list open_checkpoint $route_checkpoint]
if {[get_property PART [current_design]] ne [dict get $route_parts $route_fixture]} {error "Part mismatch"}
set route_signature [place_clock_signature $route_out/before_clocks.tsv]
place_macro_snapshot before $route_expected $route_pairs 1 $route_out/before_macro.tsv
write_xdc -force $route_out/before.xdc
report_drc -file $route_out/before_drc.rpt
# Require a fully routed parent; retain installed command help for provenance.
if {[report_route_status -boolean_check ROUTED_FULLY] != 1 || [report_route_status -boolean_check ERRORS_IN_ROUTES] != 0} {error "Parent is not cleanly fully routed"}
# Help is retained in the canonical console log; no unsupported redirect wrapper.
help phys_opt_design
# Explicit option disables other default optimizations; no retiming requested.
route_stage physopt {phys_opt_design -placement_opt}
write_checkpoint -force $route_out/physopt_placed.dcp
place_macro_snapshot physopt $route_expected $route_pairs 1 $route_out/physopt_macro.tsv
if {[place_clock_signature $route_out/physopt_clocks.tsv] ne $route_signature} {error "Clock signature changed after physical optimization"}
write_xdc -force $route_out/physopt.xdc
report_drc -file $route_out/physopt_drc.rpt
report_timing_summary -file $route_out/physopt_timing.rpt
route_stage route {route_design}
write_checkpoint -force $route_out/routed.dcp
place_macro_snapshot routed $route_expected $route_pairs 1 $route_out/routed_macro.tsv
if {[place_clock_signature $route_out/routed_clocks.tsv] ne $route_signature} {error "Clock signature changed after routing"}
write_xdc -force $route_out/routed.xdc
report_route_status -file $route_out/route_status.rpt
set route_f [open $route_out/route_flags.tsv w]
set route_full [report_route_status -boolean_check ROUTED_FULLY]
set route_errors [report_route_status -boolean_check ERRORS_IN_ROUTES]
puts $route_f "ROUTED_FULLY\t$route_full"
puts $route_f "ERRORS_IN_ROUTES\t$route_errors"
close $route_f
report_drc -file $route_out/routed_drc.rpt
report_timing_summary -file $route_out/routed_timing.rpt
check_timing -verbose -file $route_out/check_timing.rpt
report_utilization -file $route_out/routed_utilization.rpt
report_exceptions -coverage -file $route_out/routed_exception_coverage.rpt
report_exceptions -ignored -file $route_out/routed_exceptions_ignored.rpt
report_cdc -details -all_checks_per_endpoint -no_waiver -file $route_out/routed_cdc.rpt
set route_f [open $route_out/scope.txt w]
puts $route_f "ROUTED_DIAGNOSTIC_COPIES_ONLY_NO_BITSTREAM_NO_HARDWARE_NO_CDC_PHASE_SIGNOFF"
close $route_f
if {$route_full != 1 || $route_errors != 0} {error "Native route-completion flags failed; inspect retained diagnostics"}
exit
