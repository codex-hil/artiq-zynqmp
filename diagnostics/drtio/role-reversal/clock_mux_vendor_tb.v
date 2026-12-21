// SPDX-License-Identifier: LGPL-3.0-or-later
`timescale 1ps/1ps
module tb;
reg c0=0, c1=0, select=0, monitor=0;
wire original_out, candidate_out;
integer changes=0, candidate_edges=0, original_short_pulses=0, stable_checks=0;
time candidate_last=0, original_last=0;
BUFGMUX original_mux(.I0(c0),.I1(c1),.S(select),.O(original_out));
BUFGMUX_CTRL candidate_mux(.I0(c0),.I1(c1),.S(select),.O(candidate_out));
defparam original_mux.BUFGCTRL_BUFGMUX.SIM_DEVICE = "7SERIES";
defparam candidate_mux.B0.SIM_DEVICE = "7SERIES";
always #4000 c0=~c0;
initial begin #137; forever #4003 c1=~c1; end
always @(candidate_out) if (monitor) begin
    if (candidate_out !== 1'b0 && candidate_out !== 1'b1) $fatal(1,"Candidate clock unknown");
    if (candidate_last != 0 && $time-candidate_last < 4000) $fatal(1,"Candidate short pulse");
    candidate_last=$time;
    candidate_edges=candidate_edges+1;
end
always @(original_out) if (monitor) begin
    if (original_last != 0 && $time-original_last < 4000) original_short_pulses=original_short_pulses+1;
    original_last=$time;
end
integer k,j;
initial begin
    #200000; monitor=1;
    for (k=0;k<256;k=k+1) begin
        #(1+(k*137)%8000); select=~select; changes=changes+1;
        #48036;
        for (j=0;j<40;j=j+1) begin
            #211;
            // Avoid delta-cycle races within 10ps of either ideal input edge.
            if (($time % 4000)>10 && ($time % 4000)<3990 &&
                (($time-137) % 4003)>10 && (($time-137) % 4003)<3993) begin
                if (candidate_out !== (select ? c1 : c0)) $fatal(1,"Candidate failed stable selection");
                stable_checks=stable_checks+1;
            end
        end
    end
    if (stable_checks < 7680) $fatal(1,"Insufficient stable selection samples");
    if (candidate_edges < 256) $fatal(1,"Insufficient observed clock edges");
    $display("CLOCKMUX_VENDOR_FUNCTIONAL_PASS changes=%0d candidate_edges=%0d original_short_pulses=%0d",changes,candidate_edges,original_short_pulses);
    $finish;
end
initial begin #30000000; $fatal(1,"Simulation watchdog"); end
endmodule
