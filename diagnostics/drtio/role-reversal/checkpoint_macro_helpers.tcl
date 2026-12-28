# SPDX-License-Identifier: LGPL-3.0-or-later
# Exact helper procedures from the independently reviewed placement script.
proc place_property {cell name} {
    if {[lsearch -exact [list_property $cell] $name] < 0} {return ""}
    return [get_property $name $cell]
}
proc place_clock_signature {path} {
    set signature {}; set f [open $path w]
    foreach c [lsort [get_clocks]] {
        set row [list $c [get_property PERIOD $c] [get_property IS_GENERATED $c] [get_property MASTER_CLOCK $c] [get_property SOURCE_PINS $c]]
        lappend signature $row; puts $f [join $row "\t"]
    }
    close $f
    if {![llength $signature]} {error "No clocks"}
    return $signature
}
proc place_macro_snapshot {phase expected pairs require_placed path} {
    set f [open $path w]; set errors {}
    set actual [get_cells -hier -quiet -filter {HU_SET == "drtio_rx_synchronizer"}]
    puts $f [join [list GROUP $phase $actual] "\t"]
    if {[lsort $actual] ne [lsort [dict keys $expected]]} {lappend errors "Macro group changed"}
    foreach name [lsort [dict keys $expected]] {
        set cell [get_cells -hier -quiet -filter [format {NAME == "%s"} $name]]
        if {[llength $cell] != 1} {puts $f [join [list MISSING $phase $name] "\t"]; lappend errors "Missing $name"; continue}
        set row [list CELL $phase $name]
        foreach property {REF_NAME HU_SET RLOC LOC BEL IS_LOC_FIXED IS_BEL_FIXED INIT} {lappend row [place_property $cell $property]}
        puts $f [join $row "\t"]
        if {[get_property REF_NAME $cell] ne "FDRE" || [get_property RLOC $cell] ne [dict get $expected $name]} {lappend errors "Cell/RLOC changed: $name"}
        if {$require_placed && ([get_property LOC $cell] eq "" || [get_property BEL $cell] eq "")} {lappend errors "Unplaced $name"}
        foreach pin [lsort [get_pins -quiet -of_objects $cell]] {
            set nets [get_nets -quiet -of_objects $pin]
            set drivers [get_pins -quiet -of_objects $nets -filter {DIRECTION == OUT}]
            set refs {}
            foreach driver $drivers {lappend refs [get_property REF_NAME [get_cells -quiet -of_objects $driver]]}
            puts $f [join [list PIN $phase $name $pin [get_property REF_PIN_NAME $pin] $nets $drivers $refs] "\t"]
            set control [get_property REF_PIN_NAME $pin]
            if {($control eq "CE" && $refs ne "VCC") || ($control eq "R" && $refs ne "GND")} {lappend errors "Control changed: $pin"}
        }
        set c [get_pins -quiet $name/C]
        puts $f [join [list CLOCKS $phase $name [get_clocks -quiet -of_objects $c]] "\t"]
    }
    foreach pair $pairs {
        lassign $pair source_c dest_d
        set source [string range $source_c 0 end-2]
        set drivers [get_pins -quiet -of_objects [get_nets -quiet -of_objects [get_pins -quiet $dest_d]] -filter {DIRECTION == OUT}]
        puts $f [join [list PAIR $phase $source_c $dest_d $drivers] "\t"]
        if {$drivers ne "$source/Q"} {lappend errors "Q-D changed: $source_c -> $dest_d"}
    }
    close $f
    if {[llength $errors]} {error [join $errors "; "]}
}
