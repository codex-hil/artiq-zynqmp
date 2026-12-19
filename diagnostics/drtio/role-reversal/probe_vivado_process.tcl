# SPDX-License-Identifier: LGPL-3.0-or-later
# Read own process only; no synthesis, project, device or hardware access.
set out $::env(BUILD_ARTIFACTS)
foreach name {maps limits status} {
    set f [open /proc/self/$name r]
    set data [read $f]
    close $f
    set f [open $out/vivado-self-$name.txt w]
    puts -nonewline $f $data
    close $f
}
set f [open $out/vivado-runtime.txt w]
puts $f "VERSION [version -short]"
puts $f "TCL [info patchlevel]"
puts $f "MAX_THREADS [get_param general.maxThreads]"
close $f
puts "VIVADO_SELF_PROCESS_CAPTURED_NO_SYNTHESIS_NO_HARDWARE"
exit 0
