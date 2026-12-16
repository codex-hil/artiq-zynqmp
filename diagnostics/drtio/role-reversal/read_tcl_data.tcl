# SPDX-License-Identifier: LGPL-3.0-or-later
# Parse data only. Never evaluate artifact commands.
set text [read stdin]
proc emit {value} {puts [binary encode base64 -maxlen 0 [encoding convertto utf-8 $value]]}
if {[lindex $argv 0] eq "list"} {
    # Tcl script parsing folds continuation lines before invoking [list ...].
    regsub -all {\\\r?\n[ \t]*} $text { } text
    foreach value [lrange $text 0 end] {emit $value}
} elseif {[lindex $argv 0] eq "commands"} {
    set chunk ""
    foreach line [split $text "\n"] {
        append chunk $line "\n"
        if {[info complete $chunk]} {
            set value [string trim $chunk]
            if {$value ne "" && ![string match {#*} $value]} {emit $value}
            set chunk ""
        }
    }
    if {[string trim $chunk] ne ""} {error "Incomplete Tcl data"}
} else {error "Expected commands or list mode"}
