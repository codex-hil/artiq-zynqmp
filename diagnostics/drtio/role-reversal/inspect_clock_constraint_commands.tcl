# SPDX-License-Identifier: LGPL-3.0-or-later
# Read-only installed command/help inventory in actual design context.
open_checkpoint synth.dcp
set out $::env(BUILD_ARTIFACTS)
set f [open $out/command_inventory.txt w]
foreach pattern {*clock* *timing* *constraint* reset_* delete_*} {
    puts $f "PATTERN $pattern"
    foreach name [lsort [info commands $pattern]] {puts $f $name}
}
close $f
foreach name {reset_clock_groups reset_timing delete_clock_groups reset_timing_constraints read_xdc} {
    puts "INSTALLED_HELP_BEGIN $name"
    if {[llength [info commands $name]]} {
        if {[catch {help $name} message]} {puts "HELP_ERROR $message"}
    } else {puts "COMMAND_ABSENT"}
    puts "INSTALLED_HELP_END $name"
}
set f [open $out/scope.txt w]
puts $f "READ_ONLY_COMMAND_HELP_NO_CONSTRAINT_CHANGED_NO_HARDWARE"
close $f
exit
