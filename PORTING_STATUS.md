2027-01-01: Corrected postroute0ab077bd79784b6bba1487f994b6b136 COMPLETED0/allinput+artifactSHA/independentreviewPASS. Nativefullroute1/errors0;48RXmacro/24QD/RLOC/control/clocks/ALLlogicalXDC preserved before/physopt/routed; existingDRC warnings unchanged. v11 WNS+.026/TNS0/0setupfails,WHS+.033/THS0/0holdfails,WPWS+.264/0pulsefails => reportedCONSTRAINEDtimingPASS only. Fourinvalidartifactcontrols REFUSED(missingmacro/extraexception/changedclock/falsefullroute). v21existing+.063/+.045/+.264 preserved. Bothfixtures nowtimingpositive withinexistingcoverage, NOTwholeCDC/IO/physicalsignoff. Priorhelpfailure/accounting retained. No bitgen/HW/voltage/waiver/sourcechange. Nextcompare finalCDC/check_timing withsource-boundstartupreset/mux/RX findings andconsolidatereadiness; physicalrevision/IO/configvoltage/calibration gatesopen.

2027-01-01: Postroute1164 FAILED1 beforephysopt: invalid command redirect athelp export; stagesonlyopenSTART/DONE, no implementation/timingresult. Actualinput/allartifact/consoleSHA+failedaccounting retained postroute-help-failure-reviewed-20270101.json. Corrected ONLYhelp wrapper to direct help retained canonicalconsole; no optimizationoption/parent/constraints change. Submitted corrected0ab077bd79784b6bba1487f994b6b136 viafreshvalidatedlicensedREST4CPU32GiB1800s, lastobservedRUNNING. Originalfailure retained/no duplicateactivejob. Strictreviewer updated consolehelp artifact expectation; no waiver. Nextcollect actualterminal/independentreview; no bit/HW, prior3fails/WNS-.059 remains latestqualifiedmeasurement.

2027-01-01: AMD2025.2 command reference confirms post-route placement_opt supported and explicit options disable other default optimizations. Submitted ONE1164f0fa49fa4e82b600250787778072 via fresh validated/licensed S10REST, lastobservedRUNNING4CPU32GiB1800s. Exact copied routed2460DCP SHA64043d4ce33f33cbbecaefcc9adc23fed60d667553d69c8d5586ed744fa76787; parent route flags required1/0. ONLYphys_opt -placement_opt thenroute; retain installedhelp,48macro/QD/RLOC/control/clocks/XDC andnativeDRC/timing/hold/route/CDC reports. Separate strict reviewer prepared; before includes existingRTSTAT10, no newseverity/exception/voltage patch. No retiming/RTL/bitgen/HW; priorroutes/v21 preserved. Nextcollect actualresult+independentreview; do not infer improvement fromsubmission or retry automatically. Hardwarephysicalrevision/IO/voltage/calibration/CDC gatesremainopen.

2027-01-01: Reviewed hash-bound full-clock-expanded post-physopt report e25c: three SYS setup paths route share62.097/53.904/53.834percent; worst15levels/8CARRY4 and final0.987ns netfo6, maxdatafo43. Cachepair7levels shareprefix; commonnetfo16 delay0.963/0.961ns plusfinalsingleload0.864/0.854ns. Fanout alone not demonstrated as sole cause. Native rounded values retained/no reconstructed exact-delay claims. Detailed bounded JSON saved remaining-delay-analysis-20270101.json. Next prepare separate post-route placement-only diagnostic after checking supported command behavior and fullmacro/clock/XDC/hold guards; NOTsubmitted/no automatic retries/RTL/constraint/bit/HWchange. v11 still3setupfails/WNS-.059; v21baseline preserved; physicalrevision/IO/voltage/calibration/CDC gates open.

2027-01-01: Controlled v11 physopt/route 2460d859e37848c1ba76154dbc922f1f completed0; independent macro48/QD/RLOC/control/clocks/logical-XDC review PASS across before/physopt/routed. Four intermediate-artifact mutations REFUSED. Setup improved 13 to3 failures, WNS -0.154 to -0.059 ns/TNS -0.112; WHS +0.033/hold0, WPWS +0.264. NOT timing closure. Readonly e25c0a53ce8b4acf851c23a2c7540878 completed0/hash-bound review: exact3 SYS->SYS 8ns paths, predictor BRAM ADDR slack-.059 and cache BRAM WEA slacks-.032/-.021. RTSTAT10 output still zero sinks/ports; no live-value/safety/waiver inference. v21 positive constrained-timing baseline preserved. No new optimization trial/bitgen/HW. Next offline detailed cell/net delay and fanout review of these3 paths before selecting any bounded optimization. Hardware revision still UNVERIFIED; IO/config-voltage/calibration/startup-reset CDC gates remain open.

2027-01-01: Actualroutedpath/net7967/5b6f completedDec29exit0+independentinput/artifactSHAreviewed. v11exact13setupendpoints allSYS->SYS8ns:5instruction/cacheBRAMaddress,7cachetagCE,1DMArawslicer; v21negativepathcensus0. RTSTAT10 eachactualsinglefinalMultiRegFDRE output segment/noINpins/noTOPports; twoFDRE ASYNC1/DONTTOUCH1/INIT0 andpreviousQ->lastD observed, no liveQvalue/alias/safety/waiver inference.4invalidartifactcontrols REFUSED(lostpath/clock/hiddenload/hiddenport). Submitted ONEv11controlled2460d859e37848c1ba76154dbc922f1f freshlicensedREST4CPU32GiB1800s: SAMEplacedDCP, onlyphys_opt fanout_opt+placement_opt thenroute, no explicitretiming/RTL/clock/constraint/severitypatch. Preserve48RXmacro/clocks atbefore/physopt/routed stages andnativeflags/reports, originalroutes/v21control retained. No bitgen/HW; collectactualeffectnext withoutautomaticretry, remainingphysicalgatesopen.

2026-12-29: Bothroutea4da/24e1 completed0 independentinput/artifactSHA+macro48/QD24/RLOC/control/clock+ALLlogicalXDCreviewPASS; nativeflags fullyrouted1/errors0,36817/36817 and49822/49822routablenets.4invalidartifactcontrols REFUSED. v11routed WNS-.154/TNS-.731/13setupfails,WHS+.033/0holdfails,WPWS+.264; v21 WNS+.063/WHS+.045/WPWS+.264/allreportedsetupholdpulsefails0 =>ONLYreportedconstrainedtimingPASS, notIO/CDC/calibration/fullphysicalsignoff. DRCexistingwarningspreserved+newRTSTAT10onewarningnet each(v11 xilinxmultiregimpl56_regs1; v21 xilinxmultiregimpl69_regs1); no severity/CFGBVS/voltagepatch. Submitted exactreadonly setupfail/RTSTATnet segments+drivers/loads/ports+boundedFFchain queries796729c9a28c4f3d871ef937cc232b0a/5b6fd903b23548e8abc5cd4f1bd8ae00,licensedfreshREST1CPU8GiB360s/cap100. No valuezero/alias/safety inference or source/clock/bitgen/HWchange. Collect actual13paths/netevidence next.

2026-12-28: v21 placement87e6 COMPLETED0/input+artifactSHA/independentreviewPASS:48macro/24QD/RLOC/control pairs+24capturedclocks+ALLlogicalXDCpreserved, nativeDRC unchanged28warnings(CFGBVS1/DPIP16/DPOP11), noerrors/critical. PRE-ROUTE setupWNS+.504/TNS0/0fails butholdWHS-.190/THS-17.906/176fails,WPWS+.264: NOTtimingqualification. Submitted bothseparatecopy route diagnostics a4da0886e44c43d59dee38291e6b5b7f(v11)/24e1feb1c74148629aa928c99de4a17e(v21), licensedfreshREST4CPU32GiB1800s each; helperproceduresbyteexact toreviewedplacement. Defaulttiming-drivenroute only/native full-route+errorflags, preserve48macro/QD/RLOC/control+clocks, savedroutedDCP beforeguards/reports. No voltage/constraint/severitypatch/bitstream/HW. Collectactualflags/routedtiming/DRC/CDCnext; physicalrevision/calibration/IO/configvoltage gatesremain.

2026-12-28: Reviewed actualv11 placementdef4(completedDec23exit0), independentinput/artifactSHA+3statechecks PASS: all48macro/24QD/RLOC/control pairs preserved andplaced, observedsitepairdelta(1,0),23capturedclocks+ALLlogicalXDCcommandsunchanged.4invalidartifactcontrols REFUSED. NativeDRC unchanged23warnings(CFGBVS1,DPIP16,DPOP6), no errors/critical; configurationvoltage NOTassumed/set. ActualPRE-ROUTE timingFAIL WNS-.326/TNS-16.685/83setupfails,WHS-.160/THS-5.096/64holdfails,WPWS+.264. no_clock/internalunconstrained0 butIO21in56out/multipleclock77 open; CDCcritical remains. MASTER_CLOCK accessorwarnings/emptyunsupportedproperties explicitlylimited/nofullmasterproof. Submittedpreparedv21 placement87e6ce968f41491ea4fe6ecfcffd6118 viafreshvalidatedlicensedREST4CPU32GiB1800s, unchangedscript/DCP/referencesverified. No route/bit/HW/waiver. Nextv21actualreview then boundedroute diagnostics; physicalrevision/calibration/CDC/configvoltage gatesremain.

2026-12-23: Actual licensedS10 APIidle/preflightVivado/migrationvalidated. Submitted firstv11 opt/place diagnostic def4ca1483c540ca8bb4b231b0ab4faa RUNNING,4CPU32GiB1800s/maxThreads4; v21 task prepared NOTsubmitted pendingfirstresult. ExactparentcombinedDCP+48cellsourceRLOC/24pair/clock/XDC references bound. Separateoptimized/placedDCPsaved beforepoststageguards; all48macroQD/control/RLOC+clocksignature mustsurvive, actualLOC/BEL recorded; nativeDRC/timing/CDC/exceptionreports withoutwaivers. No route/bitstream/HW or source/constraintpatch. Nextfirstactualstage/resultreview beforev21; physicalrevision/calibration/startupresetCDC remainopen.

2026-12-23: FullRXmacro5867/35cb BOTH COMPLETED0/inputSHA+independent artifact/sourcecensus reviewPASS:24QDpaired/48FDRE exactHU_SET/RLOC rows2..25, RX0clock->sys, allCEVCC/RGND/INIT0, all48currentlyUNPLACED. All16CDC1+8CDC2rows covered,8invalidartifactcontrols REFUSED(wrongRLOC/Qdriver/missinggroupcell/duplicateclockpair perfixture). Exactsource52FDs vs48synth: sourceleafsync0/sync1 onlydeclaration+concatassignment(2refs each),dout26vector28totalrefs/26FDQ proves sourceendpointsunused; fourFD/FD1/FD2/FD3 sourcebranches classifiedunused, NOzero/optimizer-action inference. No route/phase/CDC safety/HW claim. Next bounded separate-copy opt/place diagnostics preservingmacro/sourceconstraints; no bitstream/HW/waiver, physicalrevision/calibration/startupreset gates remain.

2026-12-23: Both initial RXmacro5679/84d6 FAILED1 exact full-group equality (prior per-pairQD/HU_SET/RLOC observations retained, NOTwholePASS):16CDC1pairs are subset32 ofactual48cells; other8pairs are exactCDC2 rows. New fullaudits5867b7c4d8e7420f803e50a0ee1c517d/35cb57c560da4c6089cd7c3201ad9b3a submitted licensedREST1CPU8GiB360s:24targetpairs mustspanactual48cells and match explicit source-bound cell/RLOC census. Source top.v SHAmatches reviewed synthesis,52sourceFDs;4source-only FD/FD_1/FD_2/FD_3 absentgroup recorded/no assumedzero/reasonqualification. All24Dtargets outsidegenericfirstDlists. No predicatewaiver/design/property/HWchanges. Collect fullcensus result next.

2026-12-23: Submitted exact newcombinedDCP RXmacro readonly audits567993144047408f96f315ea9afc1935(v11)/84d6f43039d54df1bcc3f46c2619d30b(v21), each licensedREST1CPU8GiB360s/freshresources. Target16CDC1rows bound actual newsource reports; parentcandidateDCPsha independentreviewverified. Query Q-D drivers/32cell attributes+allpincontrols/clocks/HU_SET membership andpairedRLOC X0Yi/X1Yi rows0..15. Sourceintentfile SHAbound; checked16macroDtargets outside836/1159genericfirstDlists. NO placement/route/propertychange/phase/CDCwaiver/HW, no PASS before actualresult. Collect/reviewnext; physicalrevision/startupreset gates unchanged.

2026-12-22: Bound-instance queryefa2 COMPLETED0/inputSHA verified; actual v11/v21 BUFGMUX BUFGCTRL params S0invert1,PRESELECT_I0TRUE,SIM_DEVICE7SERIES; S1override omitted. Projected simf688a29134764963ab83371c2c07626e COMPLETED0+independent artifact/input/vendorSHA review PASS: exact exported instance bytes preserved/bound actual pin inventories, unmodified vendor model elaboration actual S1=0/allotherinversions0, both256switches/3599edges, originalshortpulses0too. Sixsemanticnegativecontrols(compiledwrongS0/wrongS1/swappedinputs) REFUSED. S1resolved ONLY exported-model semantics, not blank-property inference or physical bit/CDC/phase signoff. No SDF/metastability/stoppedclock/PVT/fullFPGA/HW qualification. Next actual16RXmacro wiring/HU_SET/RLOC read-only inventory on newcombinedDCPs; startup/reset gates remain.

2026-12-22: Leaf-export580f COMPLETED0/inputSHA reviewed, explicit -file accepted. BOTH exported BUFGCTRL root modules are EMPTY declarations/ports, no instance overrides/behavior: NO parameter/polarity PASS. Submitted efa2e29d5bbf4c41b7978c542aa7a8e3 read-only bound-instance query: temporary all-design functional-format text with LUT/RAM contents stripped, data-only exact BUFGCTRL namedBUFGMUX extraction, delete temporary; only bounded instance artifact retained. Not functional/simulation/bit model; same DCPs/REST1CPU8GiB360s/freshlicense. Prior failures/emptyexport retained; collectactualparametersnext/no HW.

2026-12-22: InstalledS10help2a34 COMPLETED0/inputSHA+BEGIN/END reviewed, actual syntax standalone overrideflag/positionalfile; longdescriptionoptionalbool ambiguity preserved/notrootcauseproof. Submitted leaf-exportv3 580fd72e7985408fb76a217ad869187c with standaloneflag + explicit -file per localvendor generator, exactcommand/errorstack diagnostics. Same2new DCPs SHA-bound; REST1CPU8GiB360s/freshlicense. Prior2failedexports retained; no additional full synthesis/default inference/fullnetlist/HW. Collect actual leaf outputs or failure stack next.

2026-12-22: Help2a34 stillQUEUED(actual1running5queued), no preemption/duplicate. Useful offline preserved local2025.2 vendor scripts/sim/common/utils.tcl SHA-bound review: generator appends standalone write_all_overrides and explicit -file output. Prepared query-only variant matching pattern plus exact command/error-stack diagnostics, NOTSUBMITTED until actualS10help confirms. Local script not claimed S10identical; no proven rootcause/export/polarity PASS. Both prior failed receipts preserved, combinedconstraints remainPASS/noHW.

2026-12-22: Installed-help2a34 stillQUEUED/no duplicate. Useful offline reference firmware source review SHA-bound si5324.rs/satman main: rx_up->select_recovered true(DHOLD set/CSR/DHOLD clear/20s lock timeout)->calibrate skew; link loss PHY/core reset then select local false. Source intent ONLY/local reference, not binary provenance/running firmware/actual phase margin or absent-clock switching qualification; no I2C/CSR/Si/HW action. Effective S1 inversion still unresolved. Next existing queued help result before another bounded export.

2026-12-22: While installed-help job2a34 remains queued, completed useful offline actual critical-CDC endpoint comparison with hash-bound saved reports. Both fixtures: ONLY CDC13 destination CE0/CE1->S0/S1 changed; same source CSR pin. All16 CDC1 deterministicRX endpoint rows and3v11/4v21 CDC10 startup/status/reset rows byte-field identical. Counts16/3/2 and16/4/2. Scope ONLY emitted critical endpoint rows, not all-CDC equivalence/safety; old detail report corrected constraints/new baseline original constraints recorded. No blanket waiver/HW/default inference. Next actual installed help then bounded polarity read; no duplicate queued job.

2026-12-22: Corrected leaf-export a8964bae000b4a51b0870f6ca52faceb FAILED1 with same missing file-option error despite explicit boolean true. Prior root-cause claim withdrawn: actual parser cause unresolved, no exported netlist/polarity PASS; v11 property report retained. Both combined constraint independent reviews remain PASS. Submitted installed write_verilog help-only job 2a34b5296a2a4fe399417121beca0910 via fresh licensed REST1CPU2GiB120s/no DCP/synthesis. Actual QUEUED behind2running/4queued total; preserve other jobs/no duplicate/fallback/HW. Collect actual installed syntax before further bounded export.

2026-12-21: BOTH newmux combined a8cd/d79f completed0/inputSHA+independent artifact review PASS: exact reset/original reload/candidate command sets, 836/1159 exact firstD endpoints, fresh16 guard timings and23/24clock signatures unchanged. No CDC/timing/physical signoff. Leaf export2bc1 FAILED1 before output: write_all_overrides boolean consumed file argument; actual report_property preserved(S0 1b1/S1empty/PRESELECT_I0true). Submitted a8964bae000b4a51b0870f6ca52faceb same DCPs/scope, only explicit -write_all_overrides true per2025.2 doc. REST1CPU8GiB360s/freshlicense. No rebuild/HW/default inference; next leaf actual result/parameter review.

2026-12-21: Newmux v11 combined a8cd611d89df4963882c93e7f0110431 completed0 and independent artifact/inputSHA review PASS: exact original reload/candidate command sets, 836 firstD endpoints, fresh16 guard slacks and23clock signature unchanged. Critical/unknown CDC remains; no signoff. v21 d79f still running at check. Submitted read-only exact BUFGCTRL leaf write_verilog -cell/-write_all_overrides export 2bc1f00b8f534f48b4fe514d969b824c, both bound new DCPs, REST1CPU8GiB360s/freshlicense. Resolve omitted S1 effective inversion without default guessing; no full netlist export/HW. Binary EDF UTF8 decode failure preserved/no inference. Next actual v21+leaf receipts/review.

2026-12-21: New-source baseline jobs ccc4/8c5c completed0; independent input-hash/connectivity/fresh-guard review: CE0/1 VCC, IGNORE0/1 GND, S0/1 same CSR FDRE; 836/1159 first-stage identities, 16 fresh timed guards each, 23/24 clocks. Initial reviewer refused actual S0 inversion Verilog literal and omitted S1 property; preserved failure and revised scope explicitly keeps effective S1 polarity UNQUALIFIED (empty is not zero). Submitted combined constraint requalification a8cd611d89df4963882c93e7f0110431 / d79f569a9d844610bcfba0528770cae4 on new DCPs with fresh guard baselines, licensed REST1CPU8GiB600s. Original reload positive control before candidate. No functional/CDC/timing/physical signoff or HW; collect/review next.

2026-12-21: Read-only new-source baseline audits submitted via licensed S10 REST: v11 ccc4ab8709e3484f97e7ee2fa1652cc6; v21 8c5c9fb750fb4533a6f41d98566a7c2c. Actual new DCP hashes bound, 836/1159 exact first-stage identities, 16 prior endpoint names with freshly measured slack, clock signatures, BUFGCTRL CE/S/IGNORE drivers and detailed CDC. 1 CPU/8 GiB/360 s each. No old slack reuse, constraints edit, routing, bitstream or HW. Collect and independently review next.

2026-12-21: Both full clock-mux source candidates completed on the authorized Dell fallback and passed independent synthesis/pin/RX-clock review. v1.1: 2 GTP, 836 mr_ff cells, 262.208 s, 288.490 CPU s, peak child RSS 2912436 KiB; v2.1: 3 GTP, 1159 mr_ff cells, 331.632 s, 364.935 CPU s, peak child RSS 3043668 KiB. HP direct collectors verified every artifact hash. Exactly one BUFGMUX to BUFGMUX_CTRL primitive replacement; original XDC logical commands unchanged. New DCP hashes: v11 9c549746a89547a971b673c0817266fce38f9fd1377785a3e4fe0c5af7dbf9b1; v21 d468bff69967ec22600947ebc7447d4bb667df8a4e78e52904bda72e7f12d344. Constraint corrections still require qualification against these new checkpoints; no timing/CDC/physical-revision qualification or hardware access. Next: actual new mux driver audit and fresh guard/clock baselines before combined constraint reload. Evidence: clockmux-full-source-reviewed-20261221.json.

2026-12-21: Isolatedsimaf69/mappingbed9 completed0/input+vendor/artifactSHAreviewed.256changes/3599candidateedgesPASS, originalshortpulses0too/no hardwarefailureclaim. ActualCE-select->S0/S1-select mapping/controlconstants/inversionsverified; literal\t artifactformat parsedasdata/no rerun. BOTHfullsourcecandidates kasli-clockmux-v11/v21-synth-20261221-v1 actualRUNNING onpinnedfreeDell throughcanonicalslots; modelinactive/no preemption. Oneprimitiveonly/sourceportwiringallotherRTL/init/oldXDCunchanged. S10fullprojectnonreturn remainsdocumentedfallback despiteavailableAPI. HPdirecthashcollectorsactive/noOptiplexlargecopy. NextactualDCPinventory thenrequalifyconstraintcopies/CDC; no HW.

2026-12-21: Submittedisolatedclockmux vendorfunctionalaf690686efc64d31971f5dc2faa45336(openEDA1CPU1GiB120s) andmappingbed956128f0949699f5672c820323500(Vivado1CPU4GiB300s),freshqualifiedREST. ActualAMD2025.2retargetBUFGMUX/CTRL+BUFGCTRL/INV/glblbyteexact/hashbound,explicitSIM_DEVICE7SERIES byTBdefparam/notvendoredit.256selectchanges/driftingidealclocks/shortpulse+settlingchecks>=7680stablesamples. Originalpulsecountobservationonly; no timingbackannotation/metastability/fullfixture/HWqualification. Collectactualreceipts/mappingpins next.

2026-12-21: BOTHcone4f4f/0605 completed0/inputSHA+exact5/6targetsreviewPASS. ActualmuxBUFGCTRL CE0/CE1 drivenregisteredCSR; GTPfirstFDREalreadyASYNC1/DONOTTOUCH butFSMdecodedfanin, resetPLL/MMCMlocks+control. AMD7seriesUG953/UG472 documentsBUFGMUX_CTRL asynchronousS behavior. PreparedONLYHPbyteboundtop.vcopies withoneBUFGMUX->BUFGMUX_CTRL token/instancename+portsallotherbytesEXACT; no installedRTLchange/safetyclaim. Nextisolatedtoolmapping+switchbehavior qualification beforerebuild; separateGTPstatus/resetchecks/RXphasegatepreserved/noHW.

2026-12-21: SubmittedreadonlycontrolCDCcone4f4f69f1a0024033bedd089678dd1daa(v11/5targets),0605523e39c144228601438eec7d2a7d(v21/6targets),freshREST1CPU8GiB360s. ExactdetailreportCDC10/13source/destinationbindings+candidateDCPSHA; primitiveattrs/pins/netdrivers/4levelcones max128cells256startpoints. LUTINITonlycontrolcone/noBRAMdata. No changes/waivers/HW; collectactualtopology beforetargetedfunctional qualification. DeterministicRXphasegatepreserved.

2026-12-21: BOTHdetailCDC6ee8/d0d1 completed0/inputSHA/parentDCP/loadedXDC verified. SourceboundcriticalCDC1=16/fixture maps exactQ->D HU_SET/RLOC FDpairs of archivedXilinxRXSynchronizer, phase-adjusted deterministicmacro intent NOTsafetyproof. ClockmuxCDC13=2both;GTPstartup/status/resetCDC10=3v11/4v21. Fulltar+source-manifestbound80c11 confirmsreferenceRX/SiPhaser/GTPfilesbyteexact. check_timing no_clock0/internalunconstrained0 but missingIOdelays21in56/55out,multipleclock77,pulsewidth2/3 remain. Nextreadonlyactualfanin/attrs for mux/status/reset; no waivers/architecturechange/HW.

2026-12-21: ExistingcombinedCDCsummaryonly(~29/31lines), criticalunsafe5v11/6v21+unknownGTPdomain paths requireactualendpointdetails. Submittedread-only6ee8bcff055b4118a15e8f8dfe3a6c71(v11)/d0d15108a7414afa98038a356125f416(v21) onhash-boundactualcombinedDCPs,1CPU8GiB360s/freshRESTlicense. check_timingverbose first, report_cdc details/all_checks_per_endpoint/no_waiver perAMD2025.2 docs, summary/clocks/loadedXDC. No waiver/exceptionchange/implementation/HW. Collect/hashbind+mapactualRTL next.

2026-12-21: BOTHcombined7597/762c completed0/inputSHA+independentreviewPASS: originalreset/reloadXDCexact, candidateXDCexactminus2groups+1firstD, allclockpropertiesmatchactualreference,16guardtimingsunchangedthrough3states.8invalidartifactcontrolsREFUSED. SeparatecandidateDCPsonHP; preplaceWNS0.231/1.088 WHS0.035both NOTroute/timingCDCsignoff; criticalCDCremaining nextendpointclassification/no blanketwaivers. LocalENOSPCemptyhelperimportfailure preserved/no resultcredit;3identicalownstockDCPdedup reclaimed125.6MB/no path/contentloss. No deployment/HW.

2026-12-21: Installedprobe5b234af2 completed0 confirmsreset_timing/read_xdc available; helpreturnnotprinted/availabilityonly. AMD2025.2UG835 reset_timing doc confirmsclear+explicitreload. Submittedcombinedcopyqualification7597936dff2240da97b30a69c2bb983b(v11)/762c8ad53b4c425ea4a7d6d33a0b116b(v21),freshREST1CPU8GiB600s. Positivecontrolreset+originalreload mustpreserveclocksignature/16guards BEFORE candidate; combinedsameinvariants thenreports/separateDCP. SHA-boundminus2groups+1firstDonly. No originaloverwrite/source/route/HW. Collect+independentreviewnext.

2026-12-21: Submittedreadonlyinstalledcommand/help5b234af250aa4d7fbc68943a864fc505 inactualexplicitDCPcontext,freshqualifiedREST1CPU8GiB240s. Inventoryclock/timing/constraint/reset/delete commands+help supportednames, no resetorconstraintedit. Avoid assumingreducedXDCread removesoldexceptions. Collectactualsupportedmethod then qualifycombinedcandidatecopies; no HW.

2026-12-21: BOTHclockauditscd7d/798d actualcompleted0+input/artifact/sourceXDCSHAboundreview. Duplicate0/1; selfsame5bootstrapfamilyrootclk125_gtp_p group6v11/group7v21. PreparedSTATICcopies remove0+self6/7, keepALL45/47validasyncpairs/allothercommands;8invalidcontrolsREFUSED. NOTvendor-tested/deployed/timingCDCsignoff. Nextverifyinstalledsupportedconstraintremovalmethod andqualifycombinedfirstD+clockcleanup oncopies; no HW.

2026-12-21: Submittedactualexplicitclockfamilyaudits cd7db1dbfa854ec8a54010a9d69ec00b(v11/8groups),798d5d330a924ab4b2cd8c76cda0e45b(v21/9groups),freshqualifiedREST1CPU8GiB300s. Queriesstrictgrammar derivedOWNactualappliedXDC+DCP SHA, no artifactcommand eval. Generator3invalidcontrolsREFUSED. CollectactualA/Bsets/masterroots/duplicatecuts/selfoverlap beforecandidatecleanup; doNOTreuse stockindices. No exceptions/source/route/HW changes.

2026-12-21: BOTHactualfirstD candidates64b6/d7dc COMPLETED0/inputSHAverified+independentdata-onlyreviewPASS:836/1159 exactfirstDtargets, only1logicalXDCaddition/no existingcommandremoval,16sampledQ-Dguardtimingsunchanged/fixture. Eightofflineinvalidartifactcontrols REFUSED(extra clock,removedoldcommand,wrongendpoint,changedslack eachfixture). Actualcoverage836pins835endpoints98.21percent/v211159pins1158endpoints98.10percent, NOTwholeCDC/timingproof. CandidatesNOTdeployed/originalDCPunchanged. Nextactualexplicitclockgroups/familyselfoverlapaudit before integration; no HW.

2026-12-20: Bothactualmrffauditscompleted0/hashverified v11=836/v21=1159 firstFDREASYNC1/Qnets/zeroDloads. Preparedstrictperfixturepart/count firstDcandidate+independentdata-onlyreviewer, historicalstock1482scriptsunchanged. SubmittedS10in-memoryonly64b6a0fa90be49488bf8fe413c7c6b4b(v11)/d7dcd92d2dec424aa1dfe308a816279f(v21),1CPU8GiB300s/freshlicense. Require16actualoriginaltimedQ-Dguardsunchanged/allotherXDCcommandsretained. No candidatePASS/sourceapply/HW before receipts+review+refusalcontrols.

2026-12-20: Actualv11mrff801beabc COMPLETED0/inputSHA+HPinventoryreview:836uniqueFDRE/ASYNC_REG1, all836mr_ffnets drivenfirstQ,0loadfirstD. ActualappliedXDCfalsepathonlyresetPRE/nofirstDexception. CDCNOTqualified. Existingv21ee873b2f stillRUNNING/no result. Nextcollectv21 thenperfixturefirstDcandidate/interstagetimingguards preservingallotherconstraints; no deployment/HW.

2026-12-20: ActualexplicitDCPreadonlymr_ff audits submittedS10REST v11=801beabcb9a94ef3abcdc0c500336167/v21=ee873b2f513441fb8df21ab25fded1ce, freshqualifiedlicense/hashboundactualHPDCPs.1CPU/8GiB/300seach; firststagecell/net/DQC/clocks+originalexceptioncoverage/ignored; no exceptionchange/implementation/HW. InitialHPcrossdiskhardlinkEXDEV beforeANYsubmit preserved, copy+SHAverifiedthenone/role. HPautocollection; no largeOptiplexwrites. Nextcollect/review independentlyperfixture.

2026-12-20: BOTH DellSFP1fixturesactualexit0+DCP/pin/RXclockreviewPASS onHPdirectrecovery: v11 263s/GTP2/LUT20538FF17373/RAMB36=54+18=42DSP8; v21 332s/GTP3/LUT26306FF24451/RAMB36=57+18=82DSP17. PreplaceWNS0.231/1.088,WHS-0.330/-0.388 NOTtimingqualification. OriginalOptiplexcollectorENOSPC/incompleteDCP preservedreceipts; HPcopystatus0wasNOTcompletenessproof. DirectDell->HP complete/hashboundreviewPASS. Own122sealedinputdedup reclaimed18.6MB/no data/pathloss; furtherresultsHP. Modelleftstopped. NextactualexplicitDCPexceptions/clockfamilyaudit, no route/bit/HW/physicalrevisionchoice.

2026-12-20: OwnerexplicitTak authorized idleqwen25stop/twoKaslisynthesespriority. PinnedDellidentityverified; /slots idlefalseprocessing confirmed twice, serviceSTOPPED/MainPID0/models preserved/no autorestarter. Newv11/v21 unitskasli-v11/v21-synth-20261220-v1 BOTHactualRUNNING throughcanonicaldell-build-slot; bothlicensecheckoutPASS/synth_design entered originalfixtureparts-2/-3. RepeatedS10projectnonreturn documentedfallback/no runningjobsmoved. Auto collectorsNVMe->HPactive; actualcheckpoint/pin/clockreviewnext. No physicalrevisionselection/HW.

2026-12-20: Exactlibcexport02fa4d4d COMPLETED0/inputSHAverified/libraryhash4ebb1967 matchesactualruntime. Offlineobjdump confirms0x91037internalfutexhelper(sharedpthread_join path0x9653f->0x90f50),0xe5738clock_nanosleep; NOTvendorcallerstack/rootcauseproof. Askedownerasync explicitDellpriority/stopqwen25ONLYifnoactivequery; canonicalcomputeleasestillpreserved. Independentofflineboundednon-invasive sleep/caller diagnostic preparation remains; no newbuild/HW.

2026-12-20: Offlinetemporalreview: TID56waits58 sincefirst30ssample(normal dispatcherpossible); active58changesrunning->WAITvalue332 at391s andstays;332sleepall28samplesfrom90s/no registeredCPUticks. ~30ssamplingNOTcontinuous/nativejoinproof. Submittedshortexactpubliclibcexport02fa4d4dd3994aefbb742b17aa7443f0 freshREST tobindwaitingoffsets; no processmemory/vendorbinary/Vivado/fullbuild/HW. Collect/hashbind/offlinesymbolreview next.

2026-12-20: Noninvasivec0009578 TERMINAL124/901.60s/noDCP/noOOM; inputsSHA+HP/NVMeverified/syscallmapsreads succeeded/no ptrace. FinalTID56futexWAITvalue58,58WAITvalue332,332clock_nanosleep; fourworkers sharefutex; IPslibc0x91037/0xe5738. Tail~300s449ticks~4.49CPUsof100Hz, mostlywaiting. Join-styleconsistentNOTstack/rootcauseproof. Nextofflinetemporal/symbolreview/no speculativefullretry; Dellmodel/leasesuntouched.

2026-12-20: Ownprocqualification69d98f2e COMPLETED0/SYSCALL_MAPS_PASS; stackEACCES13 recorded/no bypass. SubmittedONEactualnon-invasiveVivadosnapshotc00095781a9a49c2a18498308b8df1fd freshqualifiedREST: observeronlyownthreadsyscall/mapsreads, same15RTL/XDC/Tcl/init inputs+900s4CPU32GiB. No ptrace/kernelstack/global/HWchanges. Collectactualterminal+maps/syscalls then decodewaitingaddresses.

2026-12-20: Submittednon-invasiveownchild/procqualification69d98f2eb0f3432d9362508264b751be freshqualifiedREST,1CPU/1GiB/60s. Readownsyscall/maps/limits/stack/wchan ONLY; permissiondenialrecorded/no bypass. No ptrace/strace/Vivado/HW. CollectbeforeactualVivadosnapshotdiagnostic; Dellmodel/leasespreserved.

2026-12-20: Pairedstartupf29b470c COMPLETEDreceipt0 butactualcontrol0/TRACED139; no project. MethodUNQUALIFIED, no originalnonreturnrootcause. Crashdigestpreserved/nativeframes0/rawnotexported. PinnedDellliveverified: qwen35inactive butPID107949 llama-server/qwen25-coder32-q6-local holdsBOTHcanonicalcomputelock+LLMlock. No preemption/fallbacklaunch. Nextnon-invasiveown/proc syscall+mapdiagnostic withoutptrace; no shared/HWchanges.

2026-12-20: Submittedpairedno-projectstartupf29b470c3ca84f8192799cad133d18ff viafreshqualifiedREST. OrdinaryVivado vsfilteredprivatestrace60seach/180sjob1CPU4GiB; actualexits/logs+boundednativeaddresscrashsummary/digest, rawenvironmentNOTexported. No synthesis/HW/sharedchanges. Collectbeforemethodqualification/rootcauseconclusions.

2026-12-20: Waittrace61bc8fd5 TERMINAL139/SIGSEGV after2.75s BEFOREstage/Tcl/project/synthesis; exact29inputsSHAverified+HP/NVMeactualtrace. Instrumentationstartupfailure is NOToriginalnonreturndiagnosis. Consolehs_err_pid59.log ininputnotexported/no claimedcrashreport. Stopfulltracedbuilds; nextshortno-projectinstrumentedstartup+owncrashpreservation toqualifymethod. NoHW/globalchanges.

2026-12-20: Privatestracequalification05b0c054 COMPLETED0/inputSHAverified/PASS owntrue trace. SubmittedONEactualwaittrace61bc8fd57fe1433998c29ca4a2bfff23 freshqualifiedREST; exact16baselineinputs/900sobserver/4CPU32GiB, ownVivado descendants filteredfutex/wait/sleep only/no payloads. Tracing maychange scheduling, no stackedtrace/rootcauseclaim. Collectactualterminal+trace beforefurtherchanges; no sharedimage/security/HWchanges.

2026-12-20: Prepared privateUbuntu22.04 strace5.16/libunwind/liblzma officialarchive packages/indexSHAverified, extractedONLYownNVMedirectory/no install. Submitted14inputRESTqualification05b0c054ed494fa3bceafa9c0b6abc8f,1CPU/1GiB/60s, tracer--version+own/bin/true only. Loader--library-path appliestraceronly/no LD_LIBRARY_PATH change toVivado. RequireactualPASSbeforediagnosingVivado; no sharedimage/security/HWchanges.

2026-12-20: Tracequalificationf7d00b6d COMPLETED0/inputSHAverified+HP/NVMe collected. Ownforkedchild PTRACE_TRACEME PASS underexistingseccomp/NoNewPrivs/no capabilities; PATHstrace/gdb/pstack/eu-stack ALLabsent. No isolationchange. Next isolatedcompatiblejob-inputtracer+trivialownchildqualification BEFORE anyVivadosynthesis; no sharedpackageinstall/HW.

2026-12-20: Submitted shortRESTtracequalificationf7d00b6dce3443799505277353dd0cfa, freshVivadoqualified/licensed. Toolpaths+securitymetadata+PTRACE_TRACEME ownforkedchild ONLY,1CPU/1GiB/60s. No externalPIDattach/privilegechange/Vivado/synthesis/HW. Collect availability/permission before choosing boundeddiagnostic; no securitypolicybypass.

2026-12-20: Threadenvcomparison7f02c6b0 TERMINAL124/900.85s/noDCP/no ENDsynth/noOOM. ActualremovedOMP/OPENBLAS/MKL=4each confirmed, exact17inputSHAverified+HP/NVMeartifacts. Removingforcedthreadvars didNOTresolve nonreturn. No further speculative synthesis variants. Next qualifyavailableown-process tracingtools/permissions thenboundedstack/syscalldiagnostic, no sharedruntime/HW changes.

2026-12-20: Staticrunnerreview+HPmatchinghash found3forcedmaththreadvars; pinnedDellimageConfig.Env+launcher doNOTsetthem (not historical liveenvproof). SubmittedONEjob-onlyremoval comparison7f02c6b0874045b4bf7053aaf3dc4277 freshqualifiedREST; exact16baselineinputs/Tcl/4CPU32GiB900sobserver unchanged. No globalrunnerchange/rootcauseclaim/HW. Collect actualremovedvalues+terminal/DCP beforefurtherbuild.

2026-12-20: DiskTMPcomparison0a36120b TERMINAL124/900.69s/noDCP/no ENDsynth/noOOM/finalfutexwait; all17inputsSHAverified+HP/NVMeartifacts. CORRECTION actualpreviousTMPDIR=/work/input/.tmp ALREADYDISK, not64MiB/tmp. Testonlychanged diskdirectory; earlierdisk-vs-tmpfsframing wasincorrect. No tempcapacity rootcauseclaim/no moreblindbuilds. Next staticrunner/environmentreview before furthercontrolleddiagnostic. NoHW/sharedchanges.

2026-12-20: Verified pinnedDellhostname/MAC+readonlyvivado-container: working launcher sets NVMeTMPDIR, vsactualS10/tmp64MiB. SubmittedONEprivatejob-localdiskTMPDIRcomparison0a36120b21a14413b36531214d1d5f3b viafreshqualifiedREST. Exact16baselineinputs/Tcl/4CPU32GiB900sobserver unchanged; onlynewwrapper TMPDIR. No globalconfig/Dellmodel/HW changes; hypothesisnotproven. Next collect existing comparison/tmpmetadata/DCP andactual synthreturn.

2026-12-20: Vivado ownprocessprobe89a38efc COMPLETED0/12.66s/inputSHAverified; collectedHP+NVMe. Actual2025.2/Tcl8.6.13/vendorlibstdc++/libtcmalloc+systemlibudev loaded. Rawldd missinglibs NOTactual loaderfailure. shm65536000B/tmp67108864B/work8388608B, stack8MiB/addressspaceunlimited; smalltmp/IPC hypothesisUNPROVEN. No synthesis/rootcause/HWcredit/sharedchanges. Next scopedruntime filesystem/IPC comparison against Dell evidence before controlled job-local test.

2026-12-19: Submitted boundedno-synthesisVivado processprobe89a38efcff9b4162a493ee7186ce4756 throughfreshqualifiedREST. Own/proc/self maps/limits/status+version/threadparameter andshm/tmp/work capacities;1CPU/4GiB/120s, Vivado90s. No project/synthesis/sharedconfiguration/HW. Collect actual loadedlibrarycontext; no fullsynthesis success inferred fromstartup.

2026-12-19: Runtimeprobe724d4d53 completed0/inputSHAverified/HP+NVMe collected. ActualS10 Ubuntu22.04.5 and LD_PRELOAD=/lib/x86_64-linux-gnu/libudev.so.1 MATCH preserved Dell launch; missingpreload hypothesis REFUTED. Rawldd unwrapped executable lacks launcherLD_LIBRARY_PATH, not evidence missinginstalledlibs; no installs/sharedchanges. Next boundedno-synthesisVivado ownloadedlibrarymap/runtime limits viaREST; no blindfullretry/v2.1/HW.

2026-12-18: One read-only runtime metadata REST probe724d4d53389f45d1987e5796cb9163ee queued, freshVivado/licenseavailable. Bounded1CPU/1GiB/60s; OS/library/launcher hashes and explicitLD_PRELOAD only; noVivado execution/license-environmentdump/sharedinstall/HW. Collect before deciding controlled runtime comparison; repeated synthtimeout8fc4 retained/no new synthesis.

2026-12-18: S10 SFP1 v1.1 retry8fc4c69e TERMINAL124 after900.53s/noDCP/no END synth_design; vendor0errors summary was NOT completion. Actual compilerCPU848.4s/peak9.10GB/noOOM. Collected HP+NVMe/all16inputsSHAverified; finalVivado futexwait. v2.1 remains deferred/no blindretry. Next exactruntime/preload/library comparison via shortRESTdiagnostic, no shared changes/HW.

2026-12-18: S10 explicit-v1.1 SFP1 retry 8fc4c69e2a4b4b969ec29705aa38e69f now RUNNING since20:19:06UTC. Log reaches Cross Boundary and Area Optimization; live CPU280s/peak5.89GB are nonfinal, no synthesis PASS/DCP result yet. Explicit-v2.1 offline17input package verified/prepared, NOT submitted pending actual v1.1 result. No hardware/Dell model changes. Next collect existing terminal result and verify checkpoint/package pins.

2026-12-18: Owner reports S10 operational. Qualified live REST Vivado2025.2/license available; submitted ONE bounded explicit-v1.1 SFP1 synthesis retry 8fc4c69e2a4b4b969ec29705aa38e69f, queued at readback. All16 prepared inputs SHA256 verified; CPU4/32GiB/960s with900s observer. Previous failures preserved; no presumed runtime fix/physical revision/timing PASS. HP automatic collection; Dell LLM unchanged/no HW access. Next collect existing job and verify DCP/package pins before v2.1.

2026-12-16: Actualstockclockaudit a382edfbb4ae4c80a3cc2026e914ec28 exit0/inputs-artifactSHAverified. Groups0/1 exactlysame10validasyncclockpairs; group8 A=B same5derivedclocks, allrootclk125_gtp_p (notindependentdomains). PreparedHASHBOUNDstockXDCcopy removesredundant0+self8, keeps ALL49validasyncpairs/allothercommands; staticproof4mutantsREFUSED(sourcechange,missinggroup,partialselfoverlap,differentfamily). CandidateNOTvendor-tested/notdeployed/no timingCDCsignoff. ActualDellmodelPID39539stillWRITEexclusive .vivado-build.lock; prepared2SFP1builds needownerprioritydecision, no preemption/requeue. Safeindependentaudits completed; next ownerreleasesmodelafterrequests orkeepsit. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/clock-group-audit-completed/report.json.

2026-12-16: Originalclockgroupaudit prepared/submittedS10REST a382edfbb4ae4c80a3cc2026e914ec28 (queued):10actualappliedXDC asynccommands hashbound, strictparsedget_clocks/get_nets-onlyqueries; readactualDCP clockPERIOD/IS_GENERATED/MASTER_CLOCK/SOURCE_PINS, exactA/Bfamilies, duplicatecutsets/sharededges/selfoverlap. No artifactcommand eval/clockexceptionchanges/synthesis/HW. Freshtool/license/inputhash verified/HPautocollection. Nextcollectaudit; Dellmodelpriority questionstillpending/no implicitservicechanges. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/clock-group-audit-job.json.

2026-12-16: ActualstockDCPfirstDcandidate Vivado completed1482endpointbinding/16timedinterstageguards, but RESTjob4806ae92681b4808a83c58155ac523e9 exit1 from MYpostparser treating multilineXDC asmanycommands; originalfailedreceipt retained/no vendor rerun. Corrected data-onlyTclinfo-complete+continuation/list parser re-reviewed exactcollectedartifacts PASS: singlelogicalfalsepathaddition/no othercommandremoval, exact1482firstD targets;16sys_clk sampledguards same7.267nsslack. Fouractualartifactmutants REFUSED(extra clock,removedoriginalcommand,secondstageendpoint,changedguardslack). Actualcoverage1482pins/1481endpoints/98.04percent retained, NOTwholeCDC/timingproof. No sourceinstall/HW/deployment. Next originalclockgroupoverlap audit; Dellmodelpriority questionpending/no implicitstop fromgo. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/mrff-candidate-artifact-review/provenance.json.

2026-12-16: S10readonlyactualDellDCPaudit a1f4fedf6bd5444c9ec7b34e3c84d906 exit0;1482uniqueFDRE/ASYNC_REG1/firstD-Q cells,1482mr_ffNETs ALLdrivenbyfirstQ andNONEloadfirstD. Originalexceptioncoverage stillonlyresetPRE/no mr_ff. Exactinput+artifacthashes/accounting HP+NVMe verified; noHW. SubmittedONEdisposableDCPcandidate4806ae92681b4808a83c58155ac523e9 (running): boundexact1482firstD targets,16timedinterstage before/afterguard, XDCmultisetonly1falsepathaddition/no removals, no clock/reset/otherconstraintchanges/deployment/signoff. Askedownerpriority ofDellmodel viaasync question underAGENTSpreservejobs; no serviceaction beforeanswer. Nextcollectcandidate. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/mrff-audit-completed/report.json.

2026-12-16: BOTH explicitDell v2waitcontrollers ended75 afterbounded30min, payloadNOTstarted/noVivado/no compilerhours; allcapacitylogs/receipts HPcollected. Readonlylslocks identifies REALblocker PID39539 llama-server/exclusiveWRITE .vivado-build.lock, cgroupqwen35-122b-local.service; preserved/NOpreempt/no autorequeue. Continuedusefuloffline work: actualstock40MiBDCP+readonlymr_ffquery submittedviaHPREST S10job a1f4fedf6bd5444c9ec7b34e3c84d906 (queued), freshtool/licensevalidation/inputSHAverified, no synth_design/constraintchanges/HW. NextcollectDCPaudit; laterDellbuildneeds authorizedmodellease release. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-16: WhilebothcanonicalDellslotswait, usefulOFFLINEaudit prepared diagnostics/drtio/role-reversal/audit_satellite_mr_ff.tcl: readonlyDCP flat/hiermr_ff nets/cellREF/ASYNC_REG/D-Q-C/clocks/drivers-loads +originalexceptioncoverage/ignored, no constraints/netlistmutation/implementation. PinnedMigen sourcebind: regs[0]onlymr_ff/allstagesasync_reg; backendtoNETexception vs actualbaseline1482attrs/missingappliedexception. Tclinfocomplete/staticreadonlycheckPASS only, vendor executionPENDING existingexplicitDCPs. No newbuild/job/HW; no automaticwaiver fromattribute. Nextcollectexistingv2controllers thenrunboundedreadonlyquery. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/mr_ff-audit-prepared.json.

2026-12-16: BOTH explicitDell firstattempts ended75 CAPACITYREFUSAL beforeVivado (canonicalslotsbusy), NOTsynthesisFAIL; receipts/logs HPautocollected. Newunique v2controllers kasli-v11/v21-synth-20261216-v2 waitcanonicaldell-build-slot bounded30min/30s polls+MemAvailable>=16GiB, no nestedflock/no repeat afterpayloadstart, compute900s then automaticNVMe+HPcollectors. ExactallHDL/XDC/init/Tcl/observerhashes verifiedsamevariant; localreceiptpathreplacementbug corrected suffix-only/no jobmutation. Capacitywait separated from compileraccounting (controller waiting_seconds aftercompletion is totalcontrollerelapsed). Offlinebaselineaudit actualmr_ff1482nets/cells butappliedXDC lacksmr_ff andonly1resetfalsepath, exceptioncoverage onlyreset: effectivenessUNQUALIFIED/no waiver. Nextcollectexistingv2jobs thenreadonlyexplicitDCPclock/endpointaudit. NoHW/route/bit/GPUchanges. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-16: Dell stock satellite comparison ACTUALexit0/DCP+allreports in362.092s, compilerCPU404.832s/0.112453h/largestchildRSS3103368KiB; automaticHPcollectionPASS/input-artifactSHAverified. Stock4GTP/mr_ff1482nets+1482cells, LUT28025/FF28022/RAMB36=57/RAMB18=98/DSP17. PREPLACEWNS0.803/WHS-0.388 andCDCcritical16+5+2 => NOtiming/CDCsignoff; originalclockgroup/exceptioncoveragepending. Workingruntime scopeStockOnly/S10rootcauseunknown. SubmittedONEeach explicitv1.1/v2.1 Dell canonicalslots unitskasli-v11-synth-20261216-v1/kasli-v21-synth-20261216-v1, samehashboundRTL/XDC/init,4threads/bounded15min, automaticNVMe+HPcollectors. Auditnowexports PACKAGE_PIN since actualmappedLOC isIPAD/OPADsite, revieweradaptedtoactualDellfinished+compilerreceipts (nofakeRESTjob). NoHW/route/bit/revisionselection. Nextcollectbothfixtures. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/dell-stock-completed/report.json.

2026-12-16: Unmodified upstream stock control717e0af287234cf3876ec66010133e7c S10exit124/900s, sameinside synth_design/noDCP; symptom alsooccursWITHOUTportpatch, patchcorrectnessNOTproved. Allinputs/logs/artifacts/accounting HP+NVMe verified. Afterrepeatedcompleteprojecttoolnonreturn, recordeddiagnosticFALLBACK toexistingDell runtime (notautomaticSSHfallbacktoS10): pinnedDell.20 exacthostname/MAC/freeRAM123707MiB, ONEstockcomparisonunitkasli-stock-env-comparison-20261216-v1 undercanonicaldell-build-slot, exactallHDL/XDC/init, DellrequiredmaxThreads4 vsS10stock1 andruntime differencesexplicit. ActuallicensecheckoutPASS/jobRUNNING; no synthesisresultyet. One-shotOptiplexcollector automatictoNVMe+HP/dell-fallback, actualcompilerchildCPU/peakRSSinstrumented. NoGPU/modelservicechanges, nohardwareaccess/route/bit/revisionselection, noS10SSH. Nextcollectexistingcomparison. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/dell-comparison.json.

2026-12-15: Diskprojectcomparison099ed12c705343a694170e5695d0f29e exit124/900s, sameinside synth_design/noEND/noDCP; diskvsinmemorymodeNOTresolved. Allactualinputs/logs/artifacts/accounting preserved. Submitted ONEunmodified upstream satellite v2.1 baselinecontrol717e0af287234cf3876ec66010133e7c (queued), exactpreviousMigen defaultsourceclosure/hashes/SFP0+3repeaters, identicaldiskdiagnosticrunnerTcl/options,32GiB/CPU4/maxThreads1/15min. This is OFFLINEcontrol notdeployment/wiringproposal; source-closure nativecompile/elab previouslyqualified, physicalrevisionnotselected. Isolatesportpatchvsbaselineenvironment; resultPENDING/noHW/route/bit. Nextcollectstockcontrol. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-15: incremental_modeOFF job905c3c0a11e34a94bf4eee50128897f4 exit124/900s; inside synth_design/noDCP/final2futex2sleep, thishypothesisNOTresolved. Allactualhash/log/accounting preserved. ReadpinnedMigenbackend _build_batch: diskcreate_project-force-name, unlike my isolated in_memorydriver. SubmittedONEdiskprojectcomparison099ed12c705343a694170e5695d0f29e (queued), ONLYcreationmodechanged vs deepbaseline5304; allHDL/XDC/init/observer/synthoptions identical, defaultincrementalmode restored by usingbaseline. No claim exactwholebackendflow/read_verilog remains unchanged, rootcauseUNPROVEN/noHW/route/bit. Nextcollectexistingjob. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-15: Deep diagnostic5304da1204dd4aa5890fae1d5aca14af exit124/900s; inside synth_design/noEND/noDCP, finalcorethreads2futex+2sleep. Own.Xil bounded snapshot collected 55files/14nonempty, includesincrSynpaths; no vendorassert/rootcauseproof. Allinputs/diagnosticfiles/hash/accounting verifiedHP+NVMe. Installedhelp lists incremental_mode off. ONEcontrolledoffcomparison905c3c0a11e34a94bf4eee50128897f4 (queued), onlythatoptionchanged/allother16inputbindings preserved exceptTcl; same32GiB/CPU4/maxThreads1/15min. Hypothesisonly/noRTL-XDCchanges/route/bit/HW. Nextcollectthisexistingcomparison. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/deep-terminal/report.json.

2026-12-15: maxThreads1/CPU4/32GiB45min job11b99a1e2daa4001af4a0b88efb613c7 TERMINALexit124, stillsynth_design/noEND/noDCP. FinalownVivado S/futexwait, last~300s CPUticks+461; sufficient evidence maxThreadschangeNOTresolved, rootcauseNOTproved. Actualjobinputs/logs/threads/accounting HP+NVMe verified. FreshvalidatedREST submittedONE15min deep diagnostic5304da1204dd4aa5890fae1d5aca14af (queued), sameallHDL/XDC/init, supported-debug_log +ownperthreadstate/CPU/wchan andbounded64MiB own.Xil diagnosticfilepreservation beforetermination. NoHW/route/bit/constraintswaiver. Nextcollectdeep evidence/no blindretry. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/thread1-cpu4-terminal/report.json.

2026-12-15: Installed Vivado2025.2 help query9bb9324e091649e6897447c50f7d2e90 exit0/HELPREADPASS after in_memoryproject. Listedthreadcontrol general.maxThreads; NO no_parallelflag in actualhelp, noneapplied. Preservedinput/hash/fullconsole/accounting HP+NVMe. FollowingactiveCPU15mininconclusivecomparison, submitted ONEmaxThreads1/CPUquota4/32GiB/45min diagnostic11b99a1e2daa4001af4a0b88efb613c7 (queued); removesCPUquota1confound, allHDL/XDC/Tcl unchanged, observeronlydeadline900to2700. No synthesis/timingPASSyet/noHW/route/bit. Nextcollectthisexistingjob. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-15: Plainhelp job0c800a0816cc498a977884482e4b8779 FAILEDexit1/Common17-25 No topics matched synth_design inempty session. Preservedrealinput/logSHA/accounting; noRTL/synthesis. Submitted singlecontextinitializedquery9bb9324e091649e6897447c50f7d2e90 (queued): create_project in_memory Artix7 then synth_design -help, noRTL. Contextavailability hypothesis NOTyetproved; no speculative no_parallelflag applied. Nextcollectquery before furthersynthesis. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-15: Installed Vivadohelp job8b10a26cda2b41358e4fc2374bed0ce4 FAILEDexit1/unknown-return_string option/Common17-170; no synthesis. Realfailure/logSHA/accounting retained. Corrected plain help synth_design stdout-only submitted viaREST as0c800a0816cc498a977884482e4b8779 (queued), freshresourceschecked; no speculative no_parallelflag/new synth. Nextcollecthelp. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-15: Singlethread/maxThreads1+CPUquota1 job74256e1bdcd84a89a4a00fa630db9875 exit124 at900s INSIDEsynth_design/technology mapping, noDCP. Actualprocess samples stillCPUACTIVE last30s (+2991ticks), includes parallel_synth child: NOTproof ofdeadlock or ineffectiveworkaround. Comparison INCONCLUSIVE/15min too short to conclude. Allinputs/terminalreceipts/loghash/accounting preserved. Submitted installed-toolhelp-only REST job8b10a26cda2b41358e4fc2374bed0ce4 tofind supported serial/no_parallel option before longer boundedcomparison; NOnew synthyet/noHW. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/single-thread-terminal/report.json.

2026-12-15: Collected Dec10 terminalresults viaHPREST: v2.1 67980cdc7ec64cde9a6dcaa2ea33a6dd TIMEOUT40min/noDCP; bounded diagnostic f2c64d51f3d648cca4c664c1fde3fb88 exit124 at900s. Actualstages read_xdcRETURNED then synth_designBEGIN/noEND/nocheckpoint; ownVivado processS/futex_wait_queue in finalsamples, parentwait. This localizesnonreturn INSIDEsynth_design, notcheckpointwrite; rootcausestillUNCONFIRMED. Allinputs/logs/artifacts/accounting verifiedHP+NVMe. Freshvalidatedresources submitted ONEsinglethreadcomparison74256e1bdcd84a89a4a00fa630db9875 (running), sameallRTL/XDC/init/observer hashes, ONLYmaxThreads4to1 andCPUquota4to1,32GiB/bounded15min. NoHW/route/bit/physicalrevisionselection. Nextcollectthisexistingcomparison. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-10: v1.1 32GiB job6f7f8ac7c9794db2a9ee8ff7514c2b16 TERMINALTIMEOUT40min, no DCP/artifacts, consoleends synthesis0errors/0critical/200warnings; toolcommand didnotreturn, blockingpointunknown. HP+NVMe logs/inputSHA/terminalreceipt preserved, no completePASS. v2.1 67980cdc7ec64cde9a6dcaa2ea33a6dd nowRUNNING. FreshvalidatedRESTpreflight submitted ONEbounded15min diagnostic f2c64d51f3d648cca4c664c1fde3fb88 (queued): same allHDL/XDC/init hashes, observed8Tclstages+ownVivado descendantstate/CPU/wchan only, explicitartifactlog; wrapper900s/worker960s/32GiB. No environment/secretsdump/HW/route/bitstream/clockexceptionwaiver. Next collect theseexistingjobs before anotherretry. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-10: Existing32G jobs unchanged v1.1RUNNING/v2.1QUEUED. Prepared separate traced synthesis Tcl NOTSUBMITTED: flushed BEGIN/END around original8read/synth/checkpoint/report commands plus stages.tsv. Stripping onlyobservability reproduces originalTclbyteexact/hashreceipt; no source/constraint/option changes and no runningfile edits. This enables future timeoutdiagnosis without blindresynthesis. Next waitterminal current40minjob/collectpartialartifacts before deciding anyretry. No HW. Receipt evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/traced-template-prepared.json.

2026-12-10: Existing v1.1 32GiB job6f7f8ac7c9794db2a9ee8ff7514c2b16 log reports synthfinished0errors/0critical/200warnings, but REST job stillACTIVE and finalcheckpoint/reports unavailable; NO completejob or timing/CDC PASS. Log notadvancing past synthesis summary at latest observation; causeunknown/localreadonlyworkerlogreview found no fixedtruncation/PIPEbuffer. No cancel/retry/infrachange; retain40minbound. v2.1 remainsqueued. ExactprovisionallogSHA/path in synthesis report. Next collect actualterminalresults and inspect checkpoint/constraint objects; no HW.

2026-12-10: Existing32GiB synthesis jobs monitored via HP REST only: v1.1 6f7f8ac7c9794db2a9ee8ff7514c2b16 stillRUNNING (observed XDC application/timingoptimization, peakcgroup7.14GiB at sampled status); v2.1 67980cdc7ec64cde9a6dcaa2ea33a6dd QUEUED. No newbuilds/duplicates/completePASS. Prepared read-only collected-output reviewer with strict completed-exit0/inputSHA/checkpoint/report/pin/RXclock checks; both actual8GiB OOMreceipts refused, positivechecksPENDING. Provisional logwarning Vivado12-3521 bootstrapclock in multiplegroups recorded for finalreview/no exceptionwaiver. No HW/revisionselection/route/bitstream. Next collect samejobs and audit finalCDC/clocks/exceptions. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-10: BOTH initial satellite syntheses ended OOM/exit137 at exact8GiB cgroup limit (oom_kill1): v1.1 wall336.342s CPU0.220867h; v2.1 wall433.776s CPU0.275838h. No DCP/complete synthesis/clock-CDC verdict. Exact failedlogs/accounting collected HP+NVMe. Following diagnosed resource failure and owner RAM confirmation, HPbuildctl REST submitted unchanged15/16inputhashes with32GiB each/4CPU/40min: v1.1 6f7f8ac7c9794db2a9ee8ff7514c2b16 (queued), v2.1 67980cdc7ec64cde9a6dcaa2ea33a6dd (queued). Freshresources/licensevalidated; zero input blobs reuploaded, no S10SSH/legacyqueue. Original RTL/XDC/TCL retained. No route/bitstream/HW/revision selection. Next collect existing32Gjobs and audit actual results. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-10: Synthesis-only explicit Kasli fixtures SUBMITTED via HP REST/S10: v1.1 joba76823e744994c4f8a228977f332e5a9, v2.1 job3710f6e555704820bb0d22c94fd48b99; latest states v1.1=running,v2.1=queued. No result/timing PASS claimed. Actual source-closure job80c11ccacf594c3d847602bf22ae9c40 PASS; prior b9646828a0594a308952324b5edf290f failed missing IMA_wide external RTL, preserved. Exact source added/no stub. top.v/XDC hashes identical to previous generation; data_files explicitly exported (previous v.write writes auxiliaries to cwd). Both selected CPU variants/init closure sealed; all job inputs verified. Original XDC retained for mapped GTP/clock/mr_ff audit. HP autocollection active. No route/bitstream/HW/revision selection. Next collect existing jobs/no duplicate. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-synthesis/report.json.

2026-12-10: Actual generated Verilog/XDC and emitted GTPE2 pad/8ns RX-clock binding PASS on S10 REST job56da71ee3f9d4896974ade74f0c5e95d (stock v2.1 plus explicit v1.1/v2.1). All7 inputs and generated-file hashes verified; SFP1 pins D5/C5 TX and D11/C11 RX, explicit SFP0 absent. Source platform maps only; board revision/connector unverified. No synthesis/place/CDC/timing/HW. Existing upstream mr_ff get_nets false-path effectiveness remains UNQUALIFIED before timing signoff. HP automatic collection and actual accounting retained. Next synthesis-only source closure and mapped-XDC/clock review on S10, no physical board selection. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-verilog/report.json.

2026-12-10: ActualMigen explicitKasliport construction/finalization/fragment PASS RESTS10jobdee68cbae2d8421db2359ff684affa3a: baselinev2.1fourGTP vs explicitv1.1two/v2.1three, actualGTPE2padidentities/channel0RXclock/AUXCSRmem checked/SFP0excluded/noEthernetMAC. Fourpriorimportfailures retained(hash/log/accounting):NumPy,Jinja2,Sipyco keepalive/pyon; fixedjob-localdeps1033files+exactwheel/noRTLworkaround. All5jobinputhashes/finalcopyhashes verified. No synthesis/timing/physicalrevision/HW/leases/programming. Next generatedVerilogXDC pin/channelreview onS10 bothfixture revisions/noactualboardselection. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-elaboration/report.json.

2026-12-10: Kasli explicitport TEXTCOPY PASS48/38orderedcases/defaultbyteidentity/guard/fakepadscontrolsLEDs/negative, RESTS10job24950cea205548f18d36a77770382770 viaHPbuildctl. Fourhashes/output/twocopydigests verified/realaccountingcollected. Upstreamcommonunchanged; v1.1(1,2)/v2.1(1,2,3) fixturecopiesNVMe neitheractualrevisionselected. No Migenelaboration/GTPclockroute/synthesis/HW/leases/programming. Ethernet0excludedfromDRTIO but NOEthernetMACserviceimplemented. Next explicit-copy Migenconstruction/CSR/channel/clockref validation across supported revisions onS10; actualKASLIrevision+physicalindex required beforehardware-specificbuild. Evidence evidence/genesys-master-integration-2026-12-10/kasli-explicit-port-copy/report.json.

2026-12-10: Kasli sourceport-role review found stockcandidateMISMATCH: MiniSoCEthernetSFP0/masterDRTIOstarts1 but SatelliteBase(noSATA) upstreamSFP0. Owner topEthernet/seconddualDACGenesys; DACSFP1LIKELYnotfreshphysicalindexproof. Candidatehwrev2.1UNVERIFIED/notinferfromsecurelinkv1.1. No cables/HW/build/installedconfigchange. Next explicitupstream/excludeEthernet0 design, never swap0toDRTIOrepeater; EthernetMACservice separate gate. Evidence evidence/genesys-master-integration-2026-12-10/kasli-port-role-review/report.json.

2026-12-10: Owner confirms topSFP Ethernet/secondfromtopdual-cage DACtoGenesysZU; endpointconfirmed/logicalindexstillunverified/nocablemoves. ExplicitGenesysONrequest completed undercanonicalboardflock+plug1lease: Zigbeecoordinatoridentified .10 SLZB06p7U/baseMAC9c139e359fe0, existingstation2service old.21preflightfailed; endpointfixedto.10/privatebackup/start existingservices. OneONdelivered/statusON; ownerconfirmsboardpowered. Earlier2attemptsfailedBEFORErelaycommand. Plug+boardleasesreleased/noOFF/reset/programming/flash/Si. USBexactcableserialnotobserved/runtimeNOTverified. Nextsourcephysical/logicalSFPmappingreview; preserveEthernet/DAC. Evidence evidence/genesys-master-integration-2026-12-10/power-on/report.json.

2026-12-07: Owner reports cabling unchanged; KASLI04 SFP0 may connect to Ethernet switch, actual endpoint unknown. Candidate satellite config explicitly expects SFP0 upstream/direct Genesys SFP+ (not Ethernet switch). Role trial NOTADMITTED pending physical cable trace/endpoint identification; preserve management/no assumed unplugging or port reassignment. No HW/leases/reset/programming/network/power actions. Next owner traces existing SFP0 cable before arranging direct link.

2026-12-05: Partialmemoryoverlay PASS1211/11actualoccupiedinventoryrows/forcedfailure, S10job20261205T204840Z-4cfef35a exit0;5inputhashes/output/accounting verified. No allocation/freeareasearch/provenancepromotion/HW/leases/cache/runtimechange. Offlinecomponent snapshot recorded; physicalDRTIOcabling stillAWAITINGOWNER, explicit confirmation requested. Livecaptureidentity/prodhook/realhandler/retrieval/cacheownership/freshrestorecontainment remainNOTQUALIFIED. Projectnotcomplete; next physical-role-test planning requires actual cable mapping. Evidence master-gic-memory-overlay/report.json and master-offline-readiness/report.json.

2026-12-05: Partial singlecandidate memoryoverlay implemented/NOTQUALIFIED, S10job20261205T204840Z-4cfef35a QUEUED behind1task/5inputhashesverified. Payloadvsgranulefootprint/provenancepreserved/wholeinventorypreflight; completeclaimsrefused/emptylistNOTfree. Preparedsyntheticboundaryoverflowclasses+knownoccupiedrealprobes/negativeassert; no actualaddresssearch/reservation/HW/leases/cache/runtimechange. Next collect existingjob/inspect workload outcome. Evidence evidence/genesys-master-integration-2026-12-05/master-gic-memory-overlay/report.json.

2026-12-04: Partialreadonlymemoryexclusioninventory/10filehashes: CPU1bridge20000000+58/worker20200000..20316b56, stackthrough20326b60 beyondPTLOAD; retainedCPU0mailbox..20100100/input21000000..21100000; currentrestoreclear..20100200/currentDMAsource22000000..22200000 separatelyclassified/notbinarybinding. Nomapfounddatedbuildscope/PMU_FSBL_PL_DynamicinventoryINCOMPLETE/noaddressauthority. No build/HW/leases/reset/cache/runtimechange. Next pureoverlaywithprovenance/incompleterefusal/nofreeregionrecommendation. Evidence master-gic-memory-exclusions/report.json.

2026-12-04: Combinedmanifest+ELF PASS3179/forcedfailure+parserregression5203, S10job20261204T215639Z-97fedef0 exit0;10inputhashes/output/accounting verified. Freshsameimage/actualsectionmetadata/wholeallocation/cachefootprintneighborsections+objects (touchslotendsharingrefused). COMBINED_LAYOUT_ONLY allreservation/ownership/cacheliveadmissionfalse; no actualaddress/linker/HW/leases/runtimechange. Next readonlyretainedmaplinker/nonELFCPU_DMA_restoreexclusioninventory/missingowners/noinventedfreearea. Evidence master-gic-slot-layout-composition/report.json.

2026-12-04: BoundedreadonlyELF64AArch64slotlayout PASS5203+forcedfailure+retainedmissingslotnegative, S10job20261204T215148Z-ece6bb23 exit0;5inputhashes/output/accounting verified. SyntheticPROGBITS/NOBITS/truncations/bytehashmutations/symbolbounds/overlap/uniquewritableidentityPTLOAD. PositivesELF_LAYOUT_ONLY/noownershipMMUcachelive/reservationadmission. No actualaddress/linker/HW/leases/runtimechange. Next composepreflight+ELF crosslayeridentity/footprint/mismatchchecks onS10. Evidence master-gic-slot-elf-layout/report.json.

2026-12-04: Offline slotmanifest preflight PASS3423+forcedfailure S10job20261204T214625Z-7286eec0 exit0;4inputhashes/output/accounting verified. Strictschema/uint64/overflow/hashbits/ranges/granulerounding/sharing/claims; positivesPREFLIGHT_ONLY ALLadmissionflagsfalse. OpaquefixtureNOTELF/reservation/MMU/ownershipproof; fullcontractnotimplemented. No address/linker/HW/leases/cache/runtimechange. Next boundedreadonlyELF64layoutlayer/syntheticfixtures+retainedmissingslotnegative. Evidence master-gic-slot-manifest-preflight/report.json.

2026-12-04: Slotreservation/cachevisibility admissionmanifest contract+UNQUALIFIEDnulltemplate complete/noverifier/address/reservation. ABI344B8alignment distinctplatformgranules; exactELFmaplinker/symbol/ownership/exclusions/fullgranulefootprint/mappingcrossings; offlineSTATICPASS neverliveadmission/forgedclaimrefused/resetreloadinvalidates. Fourfilehashesbound/no build/HW/leases/MMU/cache/runtime. Next pureofflinevalidator/syntheticboundaryoverflowsharingownershipstaleclaimcontrols onS10. Evidence master-gic-slot-manifest-contract/report.json.

2026-12-04: Retainedslotmemory readonlyreview complete/sevenfilehashes+ELFwalks. BSS/heap/stackandOCM useactualAttrIndx1/retainedMAIRff/WBcache; bootenablesDcache. OCM NOTuncachedshortcut; cleanupdisable notstartupstateproof. No gpr/grd/gfc symbols/reservation/addressselected/DAPvisibility/resetretentionqualification. NOLOADnotretention/crt0conditionalBSSclear. No build/HW/leases/MMU/cache/handler/runtimechange. Next copyonly reservation+visibility admissionmanifest/noarbitraryaddress/cachelinesharing. Evidence master-gic-slot-memory-review/report.json.

2026-12-04: SerializedC gpr A53/QEMU PASS7210/defaultzero/ctoroff/consumeroff/negative99, S10job20261204T213040Z-36d26317 exit0. Twelveinputs/sixELFs/output/nativevectorhashes verified. ABI344Balign8/19fields/enums; beginfailown0B/finishtake32B/ctorconsumer0B/testmain2016B/helpersseparate/notproductionaggregate. No modulemutabledata/FP/privileged/indirectcalls; only2qualifieddependencies. No prodhook/atomics/actualcapture/retrieval/HW/leases/reset/power/runtime/handler. Next readonlyretainedRAMplacement/cachevisibilityreview. Evidence master-gic-publication-a53/report.json.

2026-12-04: SerializedC gpr publicationadapter nativeASan/UBSan PASS7210/2401depth3histories+7boundarycontrols, S10job20261204T211714Z-7d5dbe8a exit0; defaultzero/ctoroff/consumeroff/forcednegativePASS. Nineinput/sixbinary/output/generatedvectorhashes/accounting verified. NotA53/concurrency/actualnestedfault/retrievalproof; no prodhook/MMIO/HW/leases/reset/power/runtime/handler. Next separateA53 ABI/instructions/stack againstsameoracle. Evidence master-gic-publication-ram/report.json.

2026-12-04: Defaultoff serializedC gpr publicationadapter implemented/NOTQUALIFIED. Begin/finish/fail/take/no-rearm/ownerdeclarations/preflightalias; constructorrefusalFAILED/consumeroffREADYpreserved. NativeS10job20261204T211714Z-7d5dbe8a QUEUED behind1task,9inputhashesverified. Planned2401depth3histories/7210controls+disabledctorconsumer/defaultzero/negative. No localbuild/A53/prodhook/concurrency/retrieval/HW/leases/reset/power/runtime/handler. Next collect existingjob/inspect result before retry. Evidence master-gic-publication-ram/report.json.

2026-12-04: Immutable serializedpublicationmodel PASS77780/boundeddepth4sevenstates10ops+directcontrols,4mutantsrefused+forcedfail, S10job20261204T211034Z-25026268 exit0. Fourinputhashes/output/accounting verified. Notuniquephysicalevents/concurrency/nestedfault/authentication/retrievalproof. No productionhook/Cadapter/cache/handler/MMIO/HW/leases/reset/power/runtime. Next defaultoff callerownedC RAMlifecycleadapter with preflight/singleuse vs independentoracle onS10. Evidence master-gic-publication-model/report.json.

2026-12-04: Single-slot diagnosticpublication offlinecontract complete/notimplemented. EMPTY->WRITING->READY->TAKEN orFAILED/no-rearm; firstvalidbeginconsumes/nestedbeginrefuseswithoutouterdamage; failedtakepreservesREADY/output/currentstatusrequired. SerializedmodelNOTatomics/nestedfaultproof. Priorhandlernonreturn foregroundreaderunavailable; DAP/otherCPU/cachevisibility/resetretention unqualified/noautomaticflushhaltreset. No build/HW/leases/runtime/prodhook. Next immutableRAMlifecycle+independentoracle onS10. Evidence master-gic-single-slot-contract/report.json.

2026-12-04: Readonly GIC integrationreadiness audit complete: RAMchain/consumer syntheticPASS separate from NOTADMITTED livecapture/currentimage/security/stacknesting/FPU/IRQ/worker/network/abortSError/stalledbus/restoration gates. Planphysicalcabling stillAWAITINGUSER. RetainedpriorhandlerNONRETURNING means foregroundretrieval cannot be assumed. Fourreporthashes bound/no newbuild/HW/leases/reset/power/runtime/handler. Next offline single-slot ownership/publication/no-rearm/nestedrefusal/freshstatus/retrieval contract; prodhook staysundefined. Evidence master-gic-integration-readiness/report.json.

2026-12-04: Private A53 synthetic diagnosticchain PASS384/sixmodes+4negative99, S10job20261204T204019Z-02d4326c exit0;10inputs/10ELFs/outputhashes/accounting verified. Independent280Bdiagnostic survives176Bfakeframe+328Brecordpoison/stalerefusal; constructor/consumerown0B/validator176B/main96B/checkers48B, notproductionaggregate. NoactualEL3/prodhook/handler/MMIO/HW/leases/reset/power/runtime/recovery. Next readonlyintegrationreadinessaudit consolidate qualifiedRAMchain vs missing livecaptureprovenance/containment/restoration evidence. Evidence master-gic-diagnostic-chain/report.json.

2026-12-04: Private synthetic wrapper+ownedrecord+grd diagnosticconsumer chain prepared/submitted S10job20261204T204019Z-02d4326c QUEUED behind2jobs/noPASS. Teninputhashes+bindings verified, source/productunchanged. Six64iterationmodes/4negativecontrols planned; diagnostic output afterframe+recordpoison/stalerefusal/noSPadmission. No actualEL3/prodhook/MMIO/HW/leases/reset/power/runtime/handler. Next collect existingjob/inspect workload outcome before retry. Evidence master-gic-diagnostic-chain/report.json.

2026-12-04: grd separateA53/QEMU PASS4243/base3595+edges648/defaultzero/2negative99, job20261204T202021Z-4ea10712 exit0. Nineinputs/eightELFs/outputs/accounting verified. ABI280B/align8/14fields, consumerown0B/constructor0B; teststack parts separate/notproductionaggregate. No modulemutabledata/helpers/FP/privilegedinstructions/defaultzero textidentical. NoactualEL3/prodhook/handler/MMIO/HW/leases/reset/power/runtime/recovery. Next private syntheticwrapper+record+diagnosticconsumer composition/lifetime aftertwo-sourcepoison. Evidence master-gic-record-diagnostic/a53/report.json.

2026-12-04: grd native edges PASS648/defaultzero/forcedassertnegative, S10job20261204T195858Z-de963e8c exit0. Sixoriginalinputs againsta0ad553/fourbinary+outputs hashes/accounting verified. BoundedHPcontroller verifieddependency and submitted EXACTONE A53job20261204T202021Z-4ea10712 QUEUED;9inputs verified, noA53PASSyet. Native total3595+648=4243. NoHW/leases/reset/power/runtime/handler/prodhook/MMIO change. Next collect existingA53job/inspect failure before retry. Evidence master-gic-record-diagnostic/edges/report.json.

2026-12-04: grd edgejob20261204T195858Z-de963e8c stillQUEUED behind3existingjobs; standardqueue tickadvancedpriorjob, timeractive. Staged9fileA53task+hashes/activityresearch; boundedHPunit genesys-grd-a53-after-edges-20261204-v1 ACTIVE. Requires actualedgePASS648/defaultzero/negative/input+binary+outputhashes then ONEA53submit; stopsfailure/timeout/ambiguity, no reordering/duplicate. A53NOTsubmitted/executed/PASSyet. No localbuild/HW/leases/reset/power/runtime/handler. Next inspect unit/edgeoutcome/A53job and collect accounting. Evidence master-gic-record-diagnostic/a53-preparation.json.

2026-12-04: grd edgejob20261204T195858Z-de963e8c remainsQUEUED/noPASS. Prepared separateA53 two-suite4243control runner/14field280BABI/defaultzero/assert99/moduleinstruction/frame audits; ASTsyntaxonly, NOTsubmitted/executed pendingedge result. Tests gain conditionalA53support/passreporting; productunchanged, priornative evidence binds original immutablejobhashes. No localbuild/HW/leases/reset/power/runtime/handler. Next collect existingedgesjob then submitA53 with activitydescription/category research. Evidence master-gic-record-diagnostic/a53-preparation.json.

2026-12-04: grd native diagnostic sanitizer PASS3595/default-zero/forcedassertnegative, S10job20261204T175107Z-f16d258d exit0;6source/4binary hashes/accounting verified. Separate648edge suite submitted job20261204T195858Z-de963e8c QUEUED behind existingjobs, activity_category research/description set perMONTHLY_USAGE,6inputhashes verified. No edge/A53/HW PASS claim; prodhook/handler/MMIO/leases/reset/power/runtime unchanged. Next collect existingedgesjob then A53 ABI/instruction qualification. Evidence master-gic-record-diagnostic/native/report.json.

2026-12-04: grd native submission still waits HP shared controller lock (submit117974; tick117190 transfers earlierKD11job20261204T173552Z-471ae09f), no jobID/noPASS. Prepared separate648-control edge suite: stale output/refusal, rawcontext bits, poison+PROT_NONE, input/output pageguards/misalignment; NOTsubmitted/executed pending firstresult. Original6sources hashunchanged. No queueintervention/duplicate/localbuild/HW/leases/reset/power/runtime change. Next monitor existing submit/inspect firstnative result then edgequalification/A53. Evidence master-gic-record-diagnostic/report.json.

2026-12-04: Default-off grd RAM diagnostic decoder implemented, NOT QUALIFIED. Separate22slot/unverifiedcontext output; SP/banked/admission/action unknown/zero/no target. Six-file native sanitizer task staged HP; existing submit PID117974 waits shared controller lock, no jobID/PASS yet. Do not duplicate submission. No test/build local/HW/leases/reset/power/runtime/handler changes. Next monitor existing submit/collect S10 workload and inspect failures; A53 still NOT_RUN. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-record-diagnostic/report.json.

2026-12-04: Owned-record consumer read-only contract review complete, not implemented. Record lacks saved-SP and trusted image/CPU/security/request provenance; raw banked words cannot satisfy proposal admission. Spec requires diagnostic22slots only/unknownSP/no target, fresh-call status/ready checks, reject forged metadata, unchanged output on refusal. Six source hashes bound; no build/compute/HW/leases/reset/power/runtime/handler change. Next separate default-off RAM diagnostic consumer plus S10 bounds/stale/forged metadata qualification. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-record-consumer-contract/report.json.

2026-12-04: Private synthetic wrapper/owned record composition PASS320 iterations (96 copies/224 non-publications), 3 negative99 controls; S10 job20261204T173257Z-a6062fef. Fake-frame/context poisoning and owned-record check after return; stale records not republished on refusal. Eight inputs/eight ELFs/output hashes verified, exit0/accounting collected. Production hook undefined; no EL3/MMIO/handler/HW/leases/reset/power/runtime change. Next read-only unverified-record consumer contract refusing admission/recovery. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-vector-record-composition/report.json.

2026-12-04: Separate A53 owned328B RAM record ABI/lifetime PASS2527 controls +default/zero +negative99 on S10 job20261204T172039Z-609afefd. 26layout values match/align8/context56, constructorown0B/no modulemutabledata/undefined/FPU/systeminstructions; reject416B/recordcheck48B/testmain944B/helpers separate/no productionaggregate. Source-context PROT_NONE and source/outputguardpages preserved. Six input/ELF hashes verified, exit0/accountingHPcollected. No actualcapture/prodhook/ELRwrite/handler/MMIO/HW/leases/reset/power/runtime change. Next private syntheticwrapper+ownedrecord composition with fakeframe poison/lifetime/disabled/refusal checks onS10. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-capture-record-a53/report.json.

2026-12-04: Default-off owned RAM capture record constructor native ASan/UBSan PASS2527 controls on S10 job20261204T171150Z-bdb7d153. Record328B owns176saved+56rawcontext, no borrowed reference; all identity/security/request/CPU/FARvalidity/admission/action flags unknown/false. Both source declarations/all16alignments/bitcopy/bounds/overlap/unchanged refusal/guardpage/lifetime after source+context overwritten/PROT_NONE passed. Default/zero no-access/textsame/no module BSS/undefined helpers. Four inputs hashverified, exit0/accounting HPcollected. No actualcapture/prodhook/ELRwrite/handler/MMIO/HW/leases/reset/power/runtime change. Next separate A53 ABI/frame/instruction/lifetime qualification onS10. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-capture-record-ram/report.json.

2026-12-04: Private synthetic A53 wrapper ABI PASS64seeds +5negative99/emptyoutput controls on S10 job20261204T170305Z-914f57d7. Seven MRS substituted by RAMliteral loads/private names only; exact8args/savedSP+16/X19-X29/22fakewords/priorchain/return verified. Actual production wrapper notlinked/executed/hookundefined, hashesunchanged. Wrapper/testcapture own16B each/testexercise272B/Cvalidator96B/prior48B/main64B, no productionaggregate/time proof. Six input/ELF hashes/accounting verified. No actualEL3capture/exceptionreturn/MMIO/HW/leases/reset/power/runtime/handler change. Next default-off owned RAM capture record/lifetime/bounds model, unknownidentity/view/request, no prodhook. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-vector-capture-abi/report.json.

2026-12-04: COPY-only default-off sync vector/unbound capture ABI PASS on S10 job20261204T164857Z-b04bfd53. Fresh original/default/zero FULL OBJECT bytes identical retained; enabled original vectors bytes identical/allrelocs preserved except one non-FPU CALL26 target to separate48Bwrapper/own16B. Eight raw savedSP/bankedargs, no ELR/SPSR/mask/GIC writes; FPU/IRQ/FIQ/SError/data symbols unchanged. Missinghook link/wrongEL/headerdisabled refused; no generated execution. Four queue+11bundle hashes verified, retainedsource/object rechecked unchanged; HP accounting collected. No HW/leases/reset/power/runtime/handler change. Next separatelynamed RAM ABI harness with synthetic read substitutions only, productionhook remainsunbound. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-vector-capture-copy/report.json.

2026-12-04: Separate A53 RAM-only C proposal layer oracle PASS11018 packets/bothviewseeds (3568unbound targets/7450refusals), S10 job20261204T163748Z-0479b8a9. Default/zero/decoder-off no targets; forcedassert99/emptyoutput; reuse/input preservation/preflight tests. ABI688Bpacket/32Bresult/4Bstate matches; proposal own320B/decoder0B/harness144B, no production aggregate/time claim. Product modules no mutabledata/FPU/privileged/indirectcallback; sole proposal dependency decoder. Fourteen inputs/ELFs/output hashes verified, exit0 wall3.433196s CPU0.001142294h peak52248576B; HP collected. No capture/framewrite/handler/MMIO/HW/leases/reset/power/runtime change. Next isolated default-off COPY sync-vector unbound capture ABI/equivalence/FPU-priorpath checks onS10; no retained edits/ELR write. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-proposal-a53/report.json.

2026-12-04: Default-off C RAM-only unbound proposal predicate native ASan/UBSan oracle PASS5505 packets (1784targets/3721refusals), S10 retry20261204T162520Z-8c532297. Full688Bpacket everybit/ABI/preservation/singleuse/preflightalias; default/zero/decoder-off allno-target. Firstjob20261204T162306Z-0e3b8642 exit1 dependency allowlist omitted native GCC __stack_chk_fail; diagnosed canary/relocation, protection retained, runner-only fix; failed accounting retained. Eleven input hashes perattempt verified. No frame/banked/output input writes/capture/handler/MMIO/HW/leases/reset/power/runtime change. Next isolated A53 proposal-layer RAM/ABI/frame/instruction/oracle qualification onS10. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-proposal-ram/report.json.

2026-12-04: A53 separate RAM176B decoder ABI/QEMU PASS2278 controls +default/zero +negativeassert99 on S10 corrected job20261204T161432Z-1635581d. Initial job20261204T160608Z-11b94e84 exit1: scanner mistook branch target d0 for FP register; diagnosed/fixed operand parser with branch/realFP controls, no decoder/test/support change; failed accounting retained. ABI232Bview/72Bcontext/align8 matches; decoder/slot own0B, test rejected288B/main960B+helpers separate/no aggregate. Seven inputs per attempt/ELFs verified; retry exit0 wall1.518982s CPU0.000424678h peak27078656B. No capture/handler/MMIO/HW/leases/reset/power/runtime change. Next isolated default-off C RAM-only unbound proposal predicate over decoder, Python oracle onS10. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-view-a53/report.json.

2026-12-04: Separate-unit A53 RAM176B decoder ABI/stack/instruction/Linux-user controls prepared and submitted S10 job20261204T160608Z-11b94e84, QUEUED behind GRAVIQ-KD11-BUFFER16-BITGEN-001 job20261204T160508Z-be834ce0. Seven input hashes verified; A53 result/accounting NOT YET AVAILABLE/no PASS claim. Test-only Linux mmap/protection/RAM helpers preserve2278-control suite; explicit ABI descriptor/own frame parts/default-zero/negativeassert checks. No preemption/duplicate/fallback/HW/leases/reset/power/runtime/handler/capture/MMIO change. Next monitor/collect EXISTING job and inspect outcome. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-view-a53/report.json.

2026-12-04: Default-off separate C RAM176B decoder native ASan/UBSan PASS2278 controls on S10 job20261204T160139Z-e8d31e4b;16unaligned inputs/allslotbits/independent fixture/bounds/overlap/metadata/preservation/real guardpage. Exactly22savedslots/no X20-X28 fabrication, banked+interruptedSP knownflags; refusal/disabled leavesoutputunchanged, currentreturnstatus required. Default/zero text identical/no BSS/undefined. Five input hashes verified; exit0 wall1.036660s CPU0.000287435h peak30982144B; HP collected. No A53/capture/handler/MMIO/HW/leases/reset/power/runtime change. Next separate-unit A53 RAM harness/ABI/frames/instruction/default-off qualification onS10. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-view-ram/report.json.

2026-12-04: Read-only actual-layout176B frame-view MODEL PASS1658 controls on S10 job20261204T155506Z-0daa7bca:1276 unbound proposals/382 refusals. Audited22slots decoded, X20-X28 None; ELR/SPSR separate/missing refuses, IRQ208B/mutable/wronglength/overflow/guard/ESR/replay controls; input+returned ELR unchanged. Layout/code fixtures different images, no live identity claim. Seven input hashes verified; exit0 wall0.288850s CPU0.000079977h peak20967424B; HP collected. No generated execution/HW/leases/reset/power/runtime/handler changes. Next isolateddefault-off C RAM decoder/bounds/preservation qualification onS10, no realcapture/backend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-frame-view/report.json.

2026-12-04: Retained A53 sync vector file audit complete:11paired saves/restores=176B; X1slot168/X2slot144/X30slot8, X20-X28 absent. Sync has NO ELR/SPSR RAM slots; C dispatch Data=NULL/no saved-SP argument. Virtual full snapshot cannot be cast to this area or redirect return by invented RAM ELR edit. IRQ208B has separate banked slots, not applicable to sync. Lazy-FPU global528B/source nesting restriction unchanged. ELF/source hashes/instruction checks recorded; no build/S10job/generated execution/HW/leases/reset/power/runtime/handler changes. Next read-only RAM frame-view adapter using actual slots plus explicit banked context, no write/install/MMIO. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-vector-frame-audit/report.json.

2026-12-04: Virtual saved-frame model PASS7027 cases on S10 job20261204T154037Z-7c93b9cc:6103 exact ELR-only model edits/924 unchanged delegations. Compiled36B/load+recovery symbols bound; GPR/SIMD/SP/SPSR/FPCR/FPSR/output bit preservation, guards/text/symbol/malformed/replay controls. Input snapshots immutable; model NOT actual BSP frame or recovery proof. Five input hashes verified, exit0 wall0.874802s CPU0.000242774h peak21159936B; HP collected. No generated execution/CPU fault injection/HW/leases/reset/power/runtime/handler changes. Next read-only retained A53 vector saved-slot/ELR/SPSR ownership audit against model. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-saved-frame/report.json.

2026-12-04: Compile-only default-disabled A53 TYPER load/continuation ABI PASS on S10 job20261204T153440Z-20215688. Exact9instructions/36B, loadLDR_W0_X1 at0x1000c/recovery0x1001c/end0x10024; fixedTYPER address/no arbitrary input. Disabled/zero no code or exports/header reference refused;13 instruction/symbol corruptions refused. No generated execution/QEMU/CPU fault injection/handler install/HW/leases/reset/power/runtime change. Three source hashes/ELF verified, exit0 wall0.251936s CPU0.000071219h peak19619840B; HP collected. Next RAM saved-frame continuation model preserving all state except explicit ELR, no live backend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-fault-load-abi/report.json.

2026-12-04: Synthetic fault-declaration predicate/model PASS164 cases on S10 job20261204T152947Z-441568f5. Exact binding/PC/FAR/instruction/syndrome/context/request/active/nesting matching, all64 ESR bit flips/unrelated FPU-IRQ-FIQ-SError/malformed/singleuse controls. Match is MOCK_MATCH_ONLY; no recovery action/frame change/admission. Arm docs warn SEA may be unrecoverable; matching labels not platform proof. Three hashes verified, exit0 wall0.128483s CPU0.000035473h peak19685376B; HP collected. No HW/leases/reset/power/runtime/handler changes. Next compile-only default-disabled A53 load/continuation ABI contract, no MMIO execution or handler install. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-fault-model/report.json.

2026-12-04: Retained CPU0 ELF/source read-only GIC access review complete/LIVE CALLBACK NOT ADMITTED. Hash-bound ELF static walk maps both GIC bases into2MiB Device block; linked startup EL3 (EL1→error), actual live EL/bank/image unproven. Sync table slot1→0x5474 handler selfloops0x5478; SError selfloops0x5480. Raw MMIO fault cannot return RAM callback error; no bus-time bound. EL3 stack reservation0xa000 not headroom/IRQ-FPU proof. Nine source hashes/disassembly recorded; no build/S10job/HW/leases/reset/power/runtime/handler changes. Next narrow synchronous-fault admission predicate spec/RAM model, preserve unrelated/FPU/SError behavior; no live backend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-retained-access-review/report.json.

2026-12-04: S10 single-view separate-unit exact-main RAM-service composition job20261204T151922Z-83c79bec PASS12cases x6000turns plus missinghook99/noPASS. Fixed callback view/NSABPR exclusion, service order, busy/fault/withdrawal controls; default-off/module-off no module data/undefineds. Step own144B/hook48B/callbackentry32B/read64B/context32B, owner5360B aligned64, no production aggregate/time claim. 617 bundle inputs/4 queue inputs/ELFs verified; unchanged copied main object bindings/retained source hash. Exit0 wall1.825522s CPU0.000497906h peak37908480B, HP autofetch. No HW/leases/reset/power/runtime change. Next read-only retained CPU0 MMU/GIC/abort source review for bounded single-view callback admission; no live backend yet. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-composition/report.json.

2026-12-04: Existing S10 job20261204T150947Z-c8cda6d6 COLLECTED PASS:64 ordered traces/43448 operations agree with independent Python plan, native ASan/UBSan6869 and A53/QEMU6869 cases plus forcedassert99/noPASS. Ten source hashes and collected ELFs verified. gsv_step wrapper0B/actual compiler .part.0 frame144B explicitly reviewed; owner5360B, arm/peek0B; no production aggregate/time claim. Default/zero text identical/no data/undefined symbols. Exit0 wall4.941834s CPU0.001345241h peak39927808B; HP autofetch. Collection only/no newjob/HW/leases/reset/power/runtime change. Next separate-unit exact-main RAM-service composition via S10; retain firmware and live backend untouched. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-a53/report.json.

2026-12-04: Single-view C payload callback order aligned with independent sorted Python plan; trace/native/A53 qualification prepared and submitted S10 job20261204T150947Z-c8cda6d6, QUEUED behind GRAVIQ-KD11-BUFFER16-POSTROUTE-001 job20261204T150918Z-9477c3c3. Ten input hashes verified; revised source NOT YET RETESTED, no PASS/accounting claim. Do not preempt/duplicate/fallback while S10 queue busy. No HW/leases/reset/power/runtime change. Next monitor/collect existing job and inspect outcome. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-a53/report.json.

2026-12-04: Isolated default-disabled single-view C RAM prototype native ASan/UBSan PASS6869 cases on S10 job20261204T150210Z-3c9849fb. All32 geometries/bothviews, callback faults, endcontext/TYPER/payload changes, bounded clear/callback/compare and recursive guards; default/zero objects no data/undefined symbols. Exit0 wall1.592858s CPU0.000427404h peak49020928B; five input hashes verified/HP autofetch. Corrected maximum Secure geometry end-TYPER boundary before tests. No HW/leases/reset/power/runtime change; no A53 stack/time claim. Next independent trace comparison and A53/QEMU qualification. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-ram/report.json.

2026-12-04: ExistingS10executorjob20261204T144415Z-870ae1c6 COLLECTEDPASS79groups/9918failurevariants/fiveinputhashesMATCH. Exit0/wall49.973709s CPU0.013879704h runnercgrouppeak21180416B; HPcompleted/autofetch, previousSSHcontroltimeouts notworkloadfailure. Collectiononly/no newjob/duplicate/fallback. PythonRAM-only/noCstack/HW/leases/reset/power/runtime change. Next isolateddefaultdisabledCsingleviewcursor/staticboundclear/endcontext/TYPER/faultguards onS10; preservequalifiedtwo-viewadapter/retainedfirmware. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-executor/report.json.

2026-12-04: RAMsingleviewexecutor implemented(onecallbackORonewordcompare/turn, endcontext/TYPER/fault/cancel/withdrawalguards, otherunavailable). S10job20261204T144415Z-870ae1c6 dispatchedsamejobafterpre-dispatchloginctlSSH30stimeout; lastHPstateRUNNING, result/accountingNOTCOLLECTED dueS10SSHtimeouts. NoPASS/zerousageclaim/no duplicate/fallback/restart. Fiveinputhashesverified; onlytransportmonitorfailuresrecorded. NoHW/leases/reset/power/runtime change. Next monitor/collect EXISTINGjob afterSSHrecovers, inspectresult beforecontinuing. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-executor/report.json.

2026-12-04: S10singleviewmodel job20261204T143439Z-8e7cba92 PASS152controlgroups/all32geometries/2views/21532derivedraw-wordmutationvariants. Immutableoneviewtrace excludesNSABPR, typedTYPERrecheck+4contextdescriptions; semanticraw/state/mask/alias/contextcomparison ignoresreference/reasondifferences, missing/changedendchecksrefusemockstability. File/syntheticonly/noexecutor/livebackend; everyresult physical/hardware/runtimeFALSE. HPautofetch exit0/wall72.984s/CPU0.0202715h/peak17465344B,4inputhashesverified. NoHW/leases/reset/power/runtime change. Next isolatedRAMsingleviewexecutor oneoperation/turn, separatefromtwo-viewadapter. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-model/report.json.

2026-12-04: SourceboundCPU0single-viewcontractDRAFT complete/notimplemented. Exactlyoneimmutableview/othernull-unavailable; nosecuritytransition/othercallback. Identifiedexistingtwo-viewauto-advance+NSABPRread+startcontextonly gaps; needbegin/endcontext/taggedTYPERrecheck/semanticpayloadvsprovenancecomparison. Specceilings2x645payload+2checks=1292register/4contextcallbacks, <=1callbackOR64Bclear/turn, notHWcapacity/timeproof. No build/HW/leases/reset/power/runtime change. Next synthetic-onlysingleviewplanner+semanticcomparison. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-single-view-contract/report.json.

2026-12-04: GICphysical-admission evidenceconsolidated/NOTREADY. Sevenhistoricalrestorefiles present/hashMATCH, currentstoragePASS(noreserve/noexecution); historicalrestoration notfreshcurrentimage. No qualifiedliveCPU0bank/security/context/timeout/servicecoexistence; lockexistenceNOTavailability, nolease/HW/reset/power/deployment. Genesys-onlyread doesnotrequireKaslicable/leaseifuntouched; broaderrole/timing/recovery gatesseparate. Next single-viewCPU0observercontract/unavailableother/no securitytransition/livebackend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-physical-admission/report.json.

2026-12-04: S10-first actualresearchsoftwarejob 20261204T141538Z-81119fe8 viaHPqueue PASS separateadapter+exactmain/RAMservices12cases x1200turns +missinghook99/noPASS. ARM13.2validated/QEMU8.2.2, explicit618hashcheckedinputs/nootherprojects/secrets; copyequivalence rerun/mainobjectsunchanged. HPautofetch accounting exit0/wall1.990556s/CPU0.000497392h/peak47808512B; nofallback/licensechanges. No physicalservices/HW/leases/reset/power/runtime deployment. RAMcompositionqualification complete; next consolidate physical-observation admission evidence/currentimage/restoration/viewunknowns, noautomaticlivebinding. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-s10-composition/report.json.

2026-12-04: Separateprivateadapter A53QEMU30freshcases(enabled/defaultoff/explicit0)+assert99/noPASS PASS; sharednativeASan/UBSan20+3mutant regressionPASS. Off/0textidentical/0BSS/0undefined/callbacks; enabledlocal64alignedowner5272B. Linkedown arm0/peek0/poll160(inlinecursor), RAMread64/context48/entry64/main96/helper16; recursivepoll160 counts, noaggregateproductionbudget. Boundedmemset64/noUndefined/FP/privilegedops beyondtestSVC/sourceELFhashes. TinyDellcompile identityreverified; no retainededit/HW/leases/reset/power/deployment. Next separateadapter+exactcopiedmain RAMsentinel composition, nolivebackend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-adapter-qemu/report.json.

2026-12-04: SeparateprivateRAMforegroundadapter nativeASan/UBSan20freshprocesscases+3repeatarm/stalestatus/earlypublish mutantsPASS. Defaultoffobject0BSS/0undefined, enabledprivateowner5272B; APIarm/poll/peek, noreset/rearm/transport. Busycallbackrefusal, unavailable/readfault/context/32-224-1020geometry/pause/withdrawal/rebind controls; no A53framebudgettransfer orIRQconcurrencyproof. No retainedsourceedit/HW/leases/reset/power/runtime deployment. Next isolatedA53adapterQEMU/defaultoffBSS/wrapper-cursor-helperframes. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-foreground-adapter/report.json.

2026-12-04: Exactcopiedmain A53QEMU RAM-onlyforeground10cases x1200turnsPASS +missinghook99/noPASS. AllBSP/lwIP/worker/debug symbolsRAMsentinels, actualmainobjectsunchanged/defaultoffequivalencegate rerun. OrderTCPfast/slow/input/transfer/worker/hook, <=1callbackOR64Bclear; busy/context/first/middle/finalfail/postreadywithdrawal/permanentbusy controls. Correctedharnessperiodicbusyexpectation: afterreadybusy permanentlywithdraws; no cursorcodechange. Ownstep144/read48/context32/callbackentry32/hook64/helper16, no productionaggregate. No physicalservices/HW/leases/reset/power/runtime deployment. Next isolatedRAMadapter separatedfromsentinelharness/defaultoff/singleuse, nolivebackend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-foreground-ram/report.json.

2026-12-04: Copy-onlyretainedmain defaultOFFhook qualificationPASS: .text/.rodata/.data/rawrelocs+targetmeaning+BSSidentical original, no normalization; main80/print32/48framesunchanged. Enabledunboundobject exactlyoneundefinedplaceholder immediatelyafterworkerpoll, noextrastorage/backend/runnableimage. WrongsourceSHArefusedbeforecopy+instructioncorruptionrefused. TinyDellcompile unchangedretainedO0/SDTflags/identityreverified; originalsources/objectsunchanged. NoHW/leases/reset/power/runtime deployment. Next isolatedA53RAM-onlyforegroundhooksentinel/cursor scheduling harness, norealMMIO/retainedlink. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-foreground-copy/report.json.

2026-12-04: A53Linux-user cursorQEMU disabled1/enabled43360PASS+forcedassert99/noPASS; nativeASan/UBSan+3mutant regressionPASS. Linkedownframes step144/read96/context48/tick64/main304/memset16/memcmp16/check0; rejectedrecursive step144 stillcounts, noaggregateproductionbudget. RAMboundedhelpers5272/noUndefined/FP/privilegedops beyondtestSVC; hashes/sourceverified. TinyDellisolatedcompile, identityreverified; no firmwarepatch/HW/leases/reset/power/deployment. Next copy-onlydefaultoffforegroundnoophook+retainedobjecttext/reloc equivalence, nocursorenable/livebackend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-cursor-qemu/report.json.

2026-12-04: Isolated defaultdisabled RAMcursor ASan/UBSan disabled1+enabled43360controlsPASS,3budget/address/stalepublication mutants refused. <=1context/read OR64Bclear pereligibleturn; interleavednetwork/workersentinels/periodicbusy/all32geometries/everycallbackerror/reentry/invalidvalue/refusals. Nonzerowords match synchronousmock. Singleuse5272Bcursor/staticstaging, errors revokevalid/noIO/largeclear, completedbusywithdrawal neverrearms. NotIRQlock/walltime/QoS/bankproof; no firmwarepatch/HW/leases/reset/power/deployment. Next isolated A53cursor/QEMU+actualframes, no synchronousbudgettransfer. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-cursor/report.json.

2026-12-04: RetainedCPU0 source-only observer insertion review complete: candidateafter main.c262 genesys_kernel_poll afterTCP/input/transfer. Currentmgmt/kernel sources DIFFER retainedRPC/stateABI; no substitution. Synchronousgmo_observe1290reads unsuitableloop hook; require isolatedcursor<=1context/read perturn+boundedclear, busy/reentry/error/stalepublication guards. Lexicalanchors/hashesonly NOTtiming/CFG/provenance/IRQqualification. No firmwarepatch/build/HW/leases/reset/power/runtime deployment. Next isolateddefaultdisabled RAMcursor/interleavedmanagement+workersentinels. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-insertion/report.json.

2026-12-04: File-only syntheticv1->v2 adapter73controlsPASS all32geometries/2nonzero fixtures/exactfield-address-raw mapping+sourceimmutability. NSvisibilitymask0 exceptTYPER; NSABPRnull withoriginalraw inuninterpretedreceipt, SecureABPRexplicit synthetic alias. Rejectcapture/imagechange/truncated/unstable/override/existingoutput; sourceSHA/time/transport declarationsretained, newobservations0/alladmissionFALSE. NoHW/leases/reset/power/runtime deployment. Fileconversiontaskcomplete; next source-only retainedCPU0 defaultdisabled observer insertionpoint/foreground-management-loop review, no livebinding. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-conversion/report.json.

2026-12-04: Separate file-only GIC provenance-v2 validator64syntheticcontrolsPASS: measured/null-unavailable/raw+mask-filtered/explicitABPRalias, unknownCPU/security/context reject measured claims, all32geometries, forbidden/duplicate/missing/JSONsize/override controls. Unequalbookends retainedasunstable; everyvalidreport physicalcomplete/hardware/runtimeFALSE. Mockv1 unchanged/no livebackend/timing-envelope/authentication. Next explicit syntheticv1->v2 adapter preservingraw/unknown/alias withoutphysicalpromotion. NoHW/leases/reset/power/runtime deployment. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-manifest-v2/report.json.

2026-12-04: Primary Arm/AMD GIC semantics review complete/livebackend NOTadmitted. AMDUG1087 DIRF9030000 differsgenericCPU+1000; addexplicitDIR+AEOIRF9020024 exclusions (alreadyoutsideallowlist). Validator36+reader6567PASS. Security/CPUbankprovenance unresolved; ABPR/filteredzeros/rawprioritysemantics documented, nomock-to-livepromotion. NoHW/leases/reset/power/runtime deployment. Next separate capture-v2 manifest with measured/unavailable/filtered/alias provenance; preservev1mock. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-documentation/report.json.

2026-12-04: A53 Linux-user QEMU GIC mock disabled2/enabled43170 cases PASS +forcedassert99/noPASS. Shared native ASan/UBSan regression43172 PASS afterstaticguard placement. Linkedobserver208B (NOTprior192), RAMread80/context0/memset16/check0/main208; conditionaltestmax496B, disabled96B; noUndefined/FP/privilegedops beyond testwrite/exitSVC. Fixedboundmemset5224/source+ELFhashes verified, teststaticguard. No IRQ/MMIO/bankauthentication/worker/recovery/HW/runtime deployment. Next primary-source GIC access-semantics/security-view review before any live binding; mock qualification complete atthisscope. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-qemu/report.json.

2026-12-04: Dell identity reverified; tiny isolated ARM GNU13.2 A53 mock compile/ABI/frame audit PASS. Context24/bank2608/result5224/staticpair10448B; .bssbase64 alignment, secondstride5224 onlynaturalalignment. Enabled observer192B ownframe, wrappers0 tailcalls; disabled wrappers32/16. Only externalmemset,3indirectcallbacksites, noFP/SIMD/systeminstructions; source/objecthashes+ABI assertions, weakenedSU96negative refused. Object-only/noexecution/HW/runtime deployment; callback/memset/caller/IRQ/FPU stacks excluded. Next isolated A53 QEMU mock behavior with explicit RAM callbacks and bounded helper, no live backend. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-a53/report.json.

2026-12-04: Native C/Python GIC mock differential UBSan PASS1702 cases+2 address/order mutants refused. Independent nonzero fixture models agree exact register address/order/word/context for all32 geometries+2seeds; every after-sample word mutation in either view at32/224/1020slots rejects success. Separate static C sample buffers/test-only comparison; no collector/backend/HW/runtime deployment. Next isolated A53 mock ABI/codegen/stack audit with static storage; real bank semantics/nesting/recovery gates unchanged. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-differential/report.json.

2026-12-04: Default-disabled C GIC mock observer native ASan/UBSan PASS: disabled2/enabled43170 controls, all32TYPER geometries/everycallback failure boundary/unavailable views/narrow/reserved/cross-view refusals/buffer canaries. Fixed5224B result/max1290reads; errors erasepartialbanks+valid0; undersizedbuffer untouched/noIO. Mock-only explicit compile opt-in, noMMIO/backend/IRQconcurrency/walltime/bankauthentication or productionstack qualification. Next offline C/Python differential coverage/value mapping and independent bookends; no live deployment. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-observer-interface/report.json.

2026-12-04: Offline GIC transport review complete: management API lacks GIC/context/image endpoint; rrd-defs metadata not values, PSU/AP0 not authenticated CPU0/security bank, old RTIO/runtime loaders stop/write/reset; GEM statistics clear-on-read. No live backend selected/admitted or scripts executed. Documented image/lease/context/register-semantics/restoration gates. Next default-disabled bounded observer interface with explicit unavailable-view INCOMPLETE result, no deployment. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-transport-review/report.json.

2026-12-04: Independent mock GIC bookends PASS 3305 controls: four separate bank reads, exhaustive callback failure boundaries, register-class/view/EL/DAIF changes refused before result publication. Reader regression 6567 PASS. Synthetic-only fixed mock timestamps; no backend, context authentication, lease acquisition or HW/runtime admission. Identical bookends do not exclude ABA/intervening changes. Next review retained-runtime diagnostic transport and capture prerequisites offline before proposing any live binding. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-bookends/report.json.

2026-12-04: Offline GIC mock reader PASS 6567 controls: two declared views, 32/224/1020-slot geometry, exact read allowlist, first callback failure abort/no partial result, invalid values/context/reserved bits refused, full synthetic schema accepted without admission. No real backend/bank switching/HW/runtime changes. Next offline capture orchestration with independent before/after callback observations and instability/error refusal. Evidence: evidence/genesys-master-integration-2026-12-04/master-gic-mock-reader/report.json.

2026-11-26: File-onlyGICsnapshotvalidator34SYNTHETICcontrolsPASS: sourceidentity/CPU/lease-metadata,2bankcontexts,TYpergeometry(fullarrays+1020cap), literaltype/readcoverage/noACK-EOI, duplicateJSON/unstablebookends/refusals. CompletekindcapturestillUNVERIFIED/hardware+runtimeadmittedFALSE; outsideBSP195enabledIRQsreported. LinuxGICv2primarysourcegeometryreferenceonly, noHWdata. NoHW/leases/runtime/defaultchanges. Next disabledsource-onlysnapshotreader/mockcallback/allowlist+errorhandling, norealGICbinding. Evidence: evidence/genesys-master-integration-2026-11-26/master-gic-snapshot-validator/report.json.

2026-11-26: RetainedGICsource+ELFpriorityauditPASS: TTC0encoded4024->IRQ68/GEM4039->IRQ89 bothrequestedA0/maskedF8->A0; CPUInitializePMRF0. TimerELF w2=-96 truncatedu8A0 andGEM w4=A0 anchorsverified. BPR/ABPRnotwritteninCPUInitialize, actualbanks/enabledset/DAIF/currentEL/prioritiesunknown; equalrequestsNOTone-layernestingproof. Futurebankregistermetadataonly, ACK/EOIexcluded/nocollector/execution. Decoder/literalmacrocontrolsPASS. NoHW/runtime/defaultchanges. Next offlinefuture-snapshotcompletenessvalidator, nosyntheticadmission. Evidence: evidence/genesys-master-integration-2026-11-26/master-gic-priority/report.json.

2026-11-26: UnifiedA53sourcecopyGEMhandler->stickyobserver->staticmaster+actualRust13casesPASS8830healthy/max1buscallback. NoNEXTfakeCRI/AUXcallafterhandlerpublish:counterfrozen atfaultcall; prebegin/profile/commit/rank/finalbuffer/publication/postcomplete+zero/unknown controlsPASS. Missinghook99/false-finalready99/noPASS/hash/3noUndefined/norealHWhelperslinkedPASS. RAMrecoverystubs/ordinaryfunctioncallNOTIRQentry/inflightcontainment/GEMrecoveryormgmtproof. NoHW/runtime/defaultchanges. Next retainedGICpriority/enabled-source/nestingassumptionaudit, noliveGICaccess. Evidence: evidence/genesys-master-integration-2026-11-26/master-gem-master-start/report.json.

2026-11-26: CopiedGEMhandler A53Linux-user26RAMsentinelcasesPASS(13enabled/13defaultOFF): RX/TXeacherror/combined/unknown/zero, exactcallbacksequence+fakepointer/rings, latchseenBEFOREeveryrecoverysentinel. Missinghooknegative99/noPASS. Linkedfunctionallowlist/noUndefined/noprivilegedornondirecttransfers/sourcehashchecksPASS. FreshprocessBSS/norearm; actualrecovery/IRQentry/nesting/GEMhardwareNOTtested. NoHW/runtime/defaultchanges. Next copiedhandler->actualobserver->fullRuststartup inoneisolatedA53faultcaseharness/no-nextCRI-AUXIO. Evidence: evidence/genesys-master-integration-2026-11-26/master-gem-hook-ram/report.json.

2026-11-26: Copy-onlyGEMerrorhookOFFdefault .text+canonicalrelocsIDENTICAL retainedobject. Enabledcopy1STLRtoexplicitlatchsymbol at0x30 dominatesALL recoverycall/tailsites inclHandleEmacPsError; ErrorWord0->RET/noStore. CFGlate/absentpublication+wrongsourceSHArefusalsPASS. Onlynewundefinedsymbolmnf_copy_only_gem_fault:no storagedefinition/runnableimage. OriginalBSPsourceSHAunchanged; IRQunmask/recoverybehaviorNOTfixed/qualified. NoHW/runtime/defaultchanges. Next isolatedA53copiedhandler+RAMrecoverysentinels/order/zeroerrortests. Evidence: evidence/genesys-master-integration-2026-11-26/master-gem-hook-copy/report.json.

2026-11-26: Actualstickyatomicobserver+fullRuststart13faultcutpoints AND staticBSScaller native/A53QEMUPASS8830turns/max1buscallback/11334codec. Prebegin/profile/TXcommit/rank/finalbuffer-callback/presnapshot/postpublishedfault controls; release-store/acquire observer, immutableview/noreset; repeats+invalidreceiptsPASS. Assert99/panic101/noPASS/frozenhash+3noUndefinedPASS. NoIRQexecution/HW/runtime/defaultchanges; late-readrace/nesting/worker/clock gatesstillopen; oldstackbudgetNOTnewELF. Next disabledcopy-onlyGEMerrorhookbefore recovery/codegenaudit. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-latch-start/report.json.

2026-11-26: Isolatedstickyatomic32IRQ->foregroundfaultprototype24nativeASan/UBSancasesPASS incl4producers/80000stores/100000reads. A53-Mgeneral-regs-onlyactualMOV1/STLR/RET, seen+observerLDAR,3frames0/nohelpers;2native+3weakenedatomicinstructionmutantsREFUSED. Immutableexternalreceipt/generationview; clearlatchNOThealthqualification. NoIRQhook/HW/runtime/defaultchanges. AcquirelinearizationNOTinflight/latefaultsuccessserializationornestingproof; sticky/norearm. Next actualobserver+fullRuststartup/staticcallerfaultcutpointtests. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-fault-latch/report.json.

2026-11-26: ExactstaticnetworkELF conditionalstackauditPASS begin448/poll576/snapshot368B inclobserver/mockbus/deliberatereentry+rejectframes176/128/48. 15BLRroles/31localjumptargets/memoryhelpers/SU+Rustmetadata/sourcehashbound; guardinvert/observerregchange/missingobserverframe3mutantsREFUSED, originalhelperregressionPASS. Excludesoutercaller/IRQ/GEMrecoverynesting/FPU/liveELSP; NOTproductionstackorhighwaterproof. NoHW/runtime/defaultchanges. Next isolatedstickyIRQ->foregroundpublicationprotocol+memoryorder/A53codegen; noISRdeployment. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-static-stack/report.json.

2026-11-26: Privatealigned64B staticnetworkcaller BSS4952B native+A53QEMUPASS8830turns/max1buscallback/11334codec. Testautomaticframe5360->144B; APIbegin176/poll128/snapshot48B. Health/busreentryBUSY/outputunchanged, freshsnapshot16credits->revokedonhealthloss/noIO, consumedafterfault/newgrant/nooldgatepoison; assert99/panic101/noUndefined/hashPASS, prior20caseQEMUregressionPASS. NoHW/runtime/defaultchanges; notcompleteIRQ/observer/worker/stackqualification. Next exactlinkednetworkcaller/rejectedrecursion/observerstackaudit. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-static/report.json.

2026-11-26: Networkguardedwhole-start actualA53/QEMU20cases+11334codecPASS8830turns/max1buscallback. Latefaultfalse-successassert99/forcedhook101/noPASS/frozeninput+preexecELFhashes/3noUndefinedPASS; fullnative+oldstaticcallerQEMUregressionPASS. Chealth48/snapshot32/begin144/guardedstep128B; automaticTESTfixture5360B notproductionplacementor2KiBEL1proof. NoHW/runtime/defaultchanges; observerISRsync/nesting/FPU/inflightcontainmentstillopen. Next isolatedstaticcontextnetworkcaller+freshpublication/reentry/frame/QEMUchecks. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-start-target/report.json.

2026-11-26: Networkguardedwhole-start20nativeactualRust/mockbuscasesPASS8830healthyturns/max1buscallback. Healthbefore/afterstep+freshpublication; laststep/postsnapshotfaultsuppresssuccess/credits; newownerprestep/inbus noIO/newgatepoison; observerreentryBUSY. Pre/post/publicationcheck-removal3mutantsrefused, fullpriornativeoracle/regressionPASS. MemorypublicationcontractNOTISR/GEMobserver/inflightcontainment/nesting/clock/workerproof; noA53newcomposition. NoHW/runtime/defaultchanges. Next isolatedA53QEMU20cases+assert/panichashcontrols. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-start/report.json.

2026-11-26: Isolatedforegroundnetworkadmission57nativeASan/UBSanPASS+3mutantrefusals. Externalgeneration/receiptmask/fault guard revokesmaster toFAULT, retainsowner/ticket/firsterror; oldepochpolicydoesnotpoisonnewowner. PROFILE/SETUP/COMPLETEfaultpaths0bus/codec-sentinelcalls; noautoGEMrecovery/reset/IRQmaskormgmt hook. ReceiptmodelNOTIRQpublisher/nesting/inflightfaultcontainment; noA53/healthyactualcodecproofnewpolicy. NoHW/runtime/defaultchanges. Next separateactualRustwhole-setuphealth-before/after-step+publicationharness. Evidence: evidence/genesys-master-integration-2026-11-26/master-network-admission/report.json.

2026-11-26: FivefurtherIRQframeprobes code+canonicalrelocationidentityPASS: GEMISR208B,DHCPfine32/coarse64,ACD64,linkstatus64/linkdetect0. FoundSTATIC GEMerror->HandleEmacPsError->init_dma->XSetupInterruptSystem; XSetupInterruptSystem actual0x19b70/74/78 readsDAIF/clearsIbit7/writesDAIF. NOTobservederror/nesting, butsingle-depthIRQassumptionUNQUALIFIED withoutenabledsources/GICpriority/preemptionproof. NoHW/runtime/defaultchanges. Next isolatedfailclosedGEMerror/masterownership integrationpolicy, preservemanagement/notdeployed. Evidence: evidence/genesys-master-integration-2026-11-26/master-irq-deep/report.json.

2026-11-26: RetainedIRQsource/linkinventory+7BSPframeprobesPASS usingactualgen_bspflags/instructionidentity+canonicalrelocations (readonlystrings/exact__FILE__paths normalized, rawdiffretained). StaletoplevelDBfirstbatchREFUSED. TimerTTCstatus->XTtc_Callback->SDTapphandler; GEMsend/recv/error registrationssourcebound; enabledsetNOTobserved. Directcallee/missingframe/indirectinventoryretained; completeIRQ/nesting/FPU/liveELSPstillopen. NoHW/runtime/defaultchanges. Next resolveactualdynamicchains+transitiveframes/nestingpolicy. Evidence: evidence/genesys-master-integration-2026-11-26/master-irq-inventory/report.json.

2026-11-26: RetainedCPU0actualcallerprobePASS:main80B/timer_callback16B/TimerCounterHandler32B; DellsmallCprobe .text AND .rela.text byteidentical toretainedmain/platform/kernelobjects. ActualSDTplatform.c (notplatform_zynqmp.c), IRQexceptiontable->XScuGic_InterruptHandler dynamicdispatch; timercallsDHCP/eth_link_detect. Candidateforegroundboundaryaftergenesys_kernel_poll onlywithseparatequalifiedworkergrant; nohookinserted. IRQ/GEMtransitiveframes/nesting/FPU/liveELSP stillopen; main80+diagnostic576NOTproductionbudget. NoHW/runtime/defaultchanges. Next actualGICregistration+timer/GEMcallee/frameinventory. Evidence: evidence/genesys-master-integration-2026-11-26/master-retained-caller/report.json.

2026-11-26: FreshguardedELFstackauditPASS:rejectentries begin0/poll128/cancel0/snapshot0B, BUSY/callfree/nonstackwritesnone. Resolves13BLR/31localjumptargets+memoryhelpers; stateconditioneddiagnosticmfc_poll576B path128+80+64+64+112+128 incldeliberatereentryprobe. Not352Bhistoricalorproductionbudget. ELFhash/reproduceddisassembly/SU+Rustmetadata/3mutantrefusalsPASS (invertedguard/wrongBUSY/missingprobeframe); originalhelperregressionPASS. NoHW/runtime/defaultchanges. Next exactretainedforeground+IRQcallerboundary/probe/nestingcontract; keep productionhooksdisabled. Evidence: evidence/genesys-master-integration-2026-11-26/master-reentry-stack/report.json.

2026-11-26: Isolatedstaticcaller synchronousreentryguardPASS nativefullsuite+A53QEMU8830turns/max1buscallback+11334codec/assert99/panic101. Everyread/write/fence probesbegin/poll/cancel/snapshot+NULL:BUSY/nooutputorowner/ticket/IOmutation. Poll/cancel/snapshotguard-removal3mutantsrefused. Cframes64/128/16/0B; BSScontext4880aligned64+guard4B. Notatomic/ISR/threadlockorpaniccleanup; old352BsumNOTnewELFbudget. NoHW/runtime/defaultchanges. Next refreshguardedreentryCFG/frameaudit beforeconditionalbudget/integration. Evidence: evidence/genesys-master-integration-2026-11-26/master-static-reentry/report.json.

2026-11-26: Isolatedsource-reviewed13BLRcontractPASS:12buscalls(read/write/fence)+1strictdecoderdispatch(twoallowedtargets), frozencompiledsourceanchors/SU/Rustmetadata. Mockcallbackclosures noindirect/reentry; conditionalmfc_pollframesum352B,begin64/cancel0/snapshot0. Excludesoutercaller/IRQ/FPU/nesting; notproductionstackbound/pointeranalysisorhardwareadmission. Missingframe/changedregister/reentry3mutantsrefused. NoHW/runtime/defaultchanges. Next isolatednonreentrancyABIguard+negativecallbacktests beforeproductionproposal. Evidence: evidence/genesys-master-integration-2026-11-26/master-callback-contracts/report.json.

2026-11-26: Exactlinkedmemoryhelper+jumptableauditPASS: memcpy16B/134instructions,memset16B/90instructions, CFGSPbalanced/allreturns/nocalls. BothcomputedBRtables guarded0..19/0..10,31entriesalllocalinstructiontargets. ELFhash/reproducedLLVMdisassembly/3mutantrefusalsPASS. Doesnotqualify13BLRcallbacksites/productionIRQnesting/activeELSP; nostackbudgetorHWadmission. NoHW/runtime/defaultchanges. Next bindexactbus+decoderBLRtargets andtransitiveframes/nonreentrancy. Evidence: evidence/genesys-master-integration-2026-11-26/master-linked-helpers/report.json.

2026-11-26: ExactisolatedA53ELF callgraphinventory/hashbinding PASS aftercodecstack reductions. mfc_poll12directreachablefunctions,13BLRsites+2computedBRsites remainunresolved; memcpy/memsetmissingframemetadata. No numericcompletebudget inferred; retained208BIRQonlylowerbound. Parsercontrols covercallbacks/tails/conditionaledges/recursivegraph/missingmetadata+root+directtargetrefusal. NoHW/runtime/defaultchanges. Next resolve memoryhelperSPeffects/jumptables thenbindexactcallbacks andproductionIRQcontext. Evidence: evidence/genesys-master-integration-2026-11-26/master-caller-callgraph/report.json.

2026-11-21: FixedAUXencoders byteoracle266760calls/all256paths/capacities0..1025 PASS; upstreamunchanged. ActualA53frames leaf1104->32/star1088->32/control1088->32B; genericPacket.write removed fromtheseentries. Nativefullsuite/staticcaller+guarded24QEMU/11334codec/assert99/panic101/hash/noUndefinedPASS. NoHW/runtime/defaultchanges; notfullstack/IRQ/admission. Next completecallchain+IRQstackbudget audit. Evidence: evidence/genesys-master-integration-2026-11-21/master-encode-stack/report.json.

2026-11-21: FixedreplyRustdecoders upstreamoracle327680frames/658566ABIcalls PASS; actualA53entryframes1104->16B each, generic2144B Packet.read call removed. Nativefullregression/staticcaller+guarded24QEMU/11334codec/assert99/panic101/hash/noUndefined PASS. Notfullstack/IRQ/encodingorphysicalqualification; noHW/runtime/defaultchanges. Next encoderstack reduction withupstreambyteoracle. Evidence: evidence/genesys-master-integration-2026-11-21/master-fixed-decode-stack/report.json.

2026-11-21: Isolatedsingle-useforegroundcaller native+A53QEMUPASS:4880Bcontext inaligned64B BSS,8830turns/max1buscallback,memory-onlygatedsnapshots,noreset/replay. Cframesbegin64/poll128/cancel+snapshot0;11334codec/assert99/panic101/hashchecksPASS. Rust-Zemit-stack-sizes finalELFwarning-free:ACKdecode1104+directPacket.read2144=3248Blowerbound,notfullhighwater/ELreadiness. Archivewarningsretained/resolvedlinkinspection. NoHW/runtime/defaultchanges. Next reducefixedreplyRustdecoderstack withunchangedupstreamoracleequivalence. Evidence: evidence/genesys-master-integration-2026-11-21/master-static-caller/report.json.

2026-11-21: Initializertemporariesremoved/alias-safeinplaceinit. ActualA53beginframe4992->64B,maxCprobeframe128B,pending2320Btempinlinedaway; contextstill4880B,testfixture14976->10224B. Fullnative124pending/24guarded/priorregression,620TX+overlap/44bindASanUBSan andQEMU24+11334codec/assert99/panic101/hashchecksPASS. NotcompleteRust/lwIP/IRQ/highwaterorELreadiness; noHW/runtime/defaultchanges. Next caller/staticcontextplacement+completecallchainstackcontract, keep productionhooksdisabled. Evidence: evidence/genesys-master-integration-2026-11-21/master-small-stack/report.json.

2026-11-21: Guardedprofile->wholeasyncstart actualA53/QEMU24cases+11334codec PASS8830healthy/8834late/max1buscallback. Assert99/panic101/noPASS/frozeninputs/3ELFnoUndefined/hashesPASS. Targetcontext4880B; mfg_begin4992/map_begin2320B frames exceedretainedEL12048 individually; EL340960 notfullhighwaterproof. Ownwaiterstopped: smallsequentialCjob misclassifiedheavy; nice10/120s Dellbuild2.40s/48096KiBRSS, otherjobs/locksuntouched. NoHW/runtime/defaultchanges. Next reduceinitializercopies/recheckSU+QEMU beforeintegration. Evidence: evidence/genesys-master-integration-2026-11-21/master-guarded-start-target/report.json.

2026-11-21: RetainedBSPsource stackcontextauditPASS:EL3=1,CurrentELstartupstackselection, IRQfixed176+32=208B beforeC(lowerboundonly). NotliveSP/totalIRQ/callchainbudget;40KiBEL3 allocationnotadmissionproof. ExistingguardedA53jobstillwaiting16/90/no targetframes/executioncredit; no duplicate/HW/runtime/defaultchanges. Next jobfetchELFs/SU/layout/QEMU+combinedstackaudit. Evidence: evidence/genesys-master-integration-2026-11-21/master-retained-stack-context/report.json.

2026-11-21: Guardedstart24A53harness+unlinkedlayout/frameprobe staged/frozeninputverified/nativefullsuitePASS. TargetNOT_RUN/sharedslotbusy; boundedunit genesys-guarded-start-build-20261121-v1.service waiting90x20s/35min. RetainedOctoberELF symbols confirmEL3 40960/EL1 2048/EL0+EL2 1024B; activeEL/SP/callchain/targetframes stillunknown. NoHW/runtime/defaultchanges. Next fetchhashQEMU --guarded-start plusSU/layoutreports afterjobPASS. Evidence: evidence/genesys-master-integration-2026-11-21/master-guarded-start-emulation/report.json.

2026-11-21: Samegrant profilebind+wholeasyncstart24nativeactualRust/mockMMIOcasesPASS:8830healthy/8834lateTSCturns,max1buscallbackfromFIRSTprofileread. Profileerrors/cancels neverstartsetup, handofffault/noAUX, staleowner/newtransport preserved, postcompleteclaim/bound/heldloss revokescredits; fullnative regressionPASS. NotA53/physicalready/walltime/stackqualification; noHW/runtime/defaultchanges. Next isolatedA53QEMU24cases+assert/panic controls andstackfootprintaudit. Evidence: evidence/genesys-master-integration-2026-11-21/master-guarded-start/report.json.

2026-11-21: Guardedresumableprofilebind43ASan/UBSancasesPASS:1read/turn,readyonlyafter3reads,currentowner/ticket/epoch/reservation before+afterCB,oneattemptpergrant;staleownernodestinationclobber/faultreasonpreserved/postreadyrevoke.3unsafe mutantsrefused; nativeRust/CregressionPASS withprofile_ticket. Standalonemodel/notphysicalclock/map/flockproof/noA53; noHW/runtime/defaultchanges. Next binder+wholeasyncsetup samegrant/fromfirstreadmax1callbackloop. Evidence: evidence/genesys-master-integration-2026-11-21/master-profile-bind/report.json.

2026-11-21: Wholeasyncsetup actualCortex-A53/QEMU27cases+11334codecPASS:8827healthy/8831lateTSCturns259TX260pops16credits,max1buscallback/stepafterbind. False8826assert99/forcedtestpanic101 noPASS;3ELFnoUndefined/frozeninput/archive/preexecutionhashchecksPASS, fullnative regressionPASS. NoHW/runtime/defaultchanges. Bindstill3sync profilereads/notphysicalreadinessproof; next resumableowner/ticket/epoch guardedprofilebind beforefirstMMIO. Evidence: evidence/genesys-master-integration-2026-11-21/master-async-setup-target/report.json.

2026-11-21: Wholeasyncsetup+ownership27nativeactualRust/mockMMIOcasesPASS:7phases/259TX260pops257routecompletions/16credits8827turns(lateTSC8831), max1buscallbackperstep afterqualifiedbind. FourcutpointsACK/CRC/cancel, shortaction/route/totalbudgets, stalesessionnoMMclobber, firstfaultpreserved/postcompletecreditrevocation controlsPASS; fullpriorregressionPASS. Bindstill3sync profilereads; noelapsedtime/A53/runtime/HW/defaultproof/change. Next isolatedA53QEMU27cases+assert/panic negatives. Evidence: evidence/genesys-master-integration-2026-11-21/master-async-setup/report.json.

2026-11-21: Asynccanonical256path+rank sender1033nativeactualRustcasesPASS:257commits/pops/completions8730turns,max1buscallback/turn. All257stagesx4faults missingACK/CRC/appliedcommiterror/cancel stopwithoutnextstage/replay. Budget8729finalpopnopublication/1noIO controls,lastpollACK0/256 at8734PASS; fullnative regressionsPASS. NotA53/physical/lwIPwalltime/peerapplyproof; noHW/runtime/defaultchanges. Next separatewholeasyncsetup+foregroundownership/resumableactions/explicittotalroutingbudget. Evidence: evidence/genesys-master-integration-2026-11-21/master-async-star/report.json.

2026-11-20: AsyncAUX TX-pending/RX-pendingdriver actualRustcodec122nativecasesPASS:max1buscallback/turn, path33/rank25turns(+4lateACK). Allbaselinecallbackerror/cancel,noearlykind/commit-popreplay; strictRust CRC/wrongkind/missingACK checks andfullpriorregressionsPASS. NewAPIseparatefrommr_io/notrouting/runtime/targetproof; noHW/defaultchanges. Next canonical256path+rank asyncsender withdecodedACKcompletion/explicitbudget. Evidence: evidence/genesys-master-integration-2026-11-20/master-aux-pending/report.json.

2026-11-20: Isolatedfixed8reply resumableRX312ASan/UBSancases PASS/max1buscallback/turn;13normalturns(12bus+decode),8slots/allcallbackerror/cancel and32lease-loss controls. Decodeerror releasesonce thenpoisons; popintentbeforewrite/noearlykind/terminalnoIO;3unsafe mutantsrefused. Testdecoderonly/no newCRC/Rust/targetproof. NewasyncAPI notdrop-inmr_io. Legacyunchanged/noHW/runtime/defaultchanges. Next actualRustcodec TX/RXwirecomposition+explicitpendingdriver. Evidence: evidence/genesys-master-integration-2026-11-20/master-aux-resumable-rx/report.json.

2026-11-20: AUXoperationaudit: legacyTX n/4+10,queueTX n/4+12,fixedreplyRX7acquire+5release callbacks. NewisolatedownedpacketTX620ASan/UBSancasesPASS/max1buscallback/turn,8/40/1024B12/20/266turns; everycallbackerror/cancel, ambiguouscommitnoretry/poison,3unsafe mutantsrefused. Legacyunchanged/noHW/runtime/defaultchange; notcodec/queue/targetcomposition. Next resumablefixedreplyRX/pointerlease/exactlyoncepop. Evidence: evidence/genesys-master-integration-2026-11-20/master-aux-resumable-tx/report.json.

2026-11-20: Resumableforegroundsetup actualCortex-A53/QEMU69cases+11334codec PASS, healthy550/lateTSC552turns, RTmax1buscallback/turn.30RTcallbackfailures+30sync cancels/shortbudget controls retained. False549assert99/forcedtestpanic101 noPASS;3ELFnoUndefined/frozeninput/preexecutionhashchecksPASS; queuedbuildattempt9. Supersedespendingresumabletargetreport. NoHW/default/runtimechanges; AUXstillmulti-MMIO, countnotwalltime/AXIproof. Next remainingAUXcallback operation/ownershipaudit thenisolatedresumableAUXbackend. Evidence: evidence/genesys-master-integration-2026-11-20/master-resumable-target-execution/report.json.

2026-11-20: Actualforeground8caseA53/QEMU PASS522turns+11334codec/false-release99/forcedpanic101;3ELFhashes/noUndefined/frozeninputs verified. Priorwaitingreport superseded; no69casecredit. Newresumable69A53harness/frozeninputready/nativefullsuitePASS; genesys-resumable-build-20261120-v1.service waiting(sharedslot75), no duplicate. NoHW/runtime/defaultchanges. Next newjobfetch/hash --resumable. Evidence: evidence/genesys-master-integration-2026-11-20/master-foreground-target-execution/report.json and evidence/genesys-master-integration-2026-11-20/master-resumable-emulation/report.json.

2026-11-20: ResumableRT+foregroundgate/coordinator69nativeactualRust/mockMMIOcasesPASS. Healthy550/lateTSC552turns259TX260pops16credits; RTactionsmax1buscallback/turn.30callbackerrors+30sync cancels stopIO/holdowner/no credits; budget3failsbeforeTIMEwrite vs32adequate; fullnative regressionPASS. Notoverallcallbackwalltime/hungAXI/runtimeproof. FrozenforegroundA53jobstillwaiting78/90,newcompositionNOTincluded. NoHW/default/runtimechanges. Next collectexistingtarget thenisolatedresumabletargetharness. Evidence: evidence/genesys-master-integration-2026-11-20/master-resumable-composition/report.json.

2026-11-20: IsolatedresumableRT backend72ASan/UBSancases PASS: max1read/write/fencecallback/turn, TIME8/BUFFER20healthyturns, lastpoll10/24, wrap-safecredits afterunforce. Every8+20callbackfailure/cancel, attemptbeforewrite/terminalnoIO;3unsafe mutantsrefused. Notwalltime/hungAXI/coordinator/targetproof. ExistingforegroundA53jobstillwaiting66/90,newbackendNOTincluded. NoHW/runtime/defaultchange. Next composebackend+gate/coordinator withsufficientactionbudget; monitorqueuedtarget. Evidence: evidence/genesys-master-integration-2026-11-20/master-rt-resumable/report.json.

2026-11-20: NativeactualRust commandpolicy+drain+gate+coordinator8eventstreamsPASS:3healthy explicitquiescence->259TX260pops/16credits522turns;5missing/stale/ambiguous/cancel/recovery-noREADY streams zero targetcallbacks. Newworkerdispatchblocked/8one-shotpublicationattempts; fullnative suitePASS. FrozenforegroundA53job stillwaitingattempt47/90, newstreamsNOTincluded. NoHW/runtime/defaultchange. Next queuedtargethashQEMU thenisolatedtargetstream extension. Evidence: evidence/genesys-master-integration-2026-11-20/master-worker-drain/report.json.

2026-11-20: Workercommandclasspolicy437ASan/UBSanchecks/54matrixcases PASS;3unsafe mutantsrefused. Same-ownerRPC3/4/7 andexceptionACK6 progressthroughdrain, new1/2blocked; one-shotattempts/currentticket/epoch/event/phase required. Abandonfaultretainsowner; no implicitquiescence. Modeltokensnotwireproof/currentmailboxnoechoticket. Foregroundtargetseparatefrozenjobwaitingattempt33/90; no newA53/HW/runtime/defaultchanges. Next jobfetchQEMU andofflineRPCdrain eventstreams. Evidence: evidence/genesys-master-integration-2026-11-20/master-worker-progress/report.json.

2026-11-20: Workerdispatchsourceaudit8callsites complete: load/run NEW_WORK,3/4/7RPC progress,5abandonunknown,6exceptionrecovery. Blanketcommanddenialduringdrain can deadlockexistingRPC; same-owner progressmustremainpossible. No5/6/busy0 automaticquiescence. Foregroundtargetjobstillwaiting sharedslot attempt18/90; no duplicate/newtargetcredit. No runtimehooks/HW/defaultchange. Next commandclass hostpolicy whilemonitoringexistingtargetjob. Evidence: evidence/genesys-master-integration-2026-11-20/master-worker-dispatch-review/report.json.

2026-11-20: ForegroundA53harness3variants ready/frozeninputs remoteverified; native8composition/fullsuite andpriorcooperativeQEMU runnerregressionPASS. Newforeground targetNOT_RUN/sharedslotbusy; boundeduserunit genesys-foreground-build-20261120-v1.service waiting90x20s/35min, preflightinsideslot/compileerrorstop. No duplicatedbuild/HW/default/runtimechange. Next jobstatus thenfetch3ELFs/run --foreground hashboundnegativecontrols. Evidence: evidence/genesys-master-integration-2026-11-20/master-foreground-emulation/report.json.

2026-11-20: Foregroundgate+coordinator actualRust/sharedmockMMIO8hostcases PASS: nogrant/noIO, dispatchblockeddrain/setup/held/fault, healthy259TX260pops522turns, explicitreleaseonly. One setupclaimpergrant preventsreplay; staleoldstep/cancel cannotfaultnewowner. Ownership115ASan/UBSan andpriorwholecodec/coordinatorregressionsPASS. Newcodehostonly/noHW/runtime/defaultchanges. Next A53QEMUforegroundcomposition+negatives. Evidence: evidence/genesys-master-integration-2026-11-20/master-foreground-composition/report.json.

2026-11-20: Isolatedforeground ownershippolicy115hostchecks ASan/UBSan PASS;3unsafe mutants refused(auto-release success,dispatchduringreservation,dropfaultticket). Workerdrain blocksdispatch, explicitquiescence/currentticket beforemastergrant; successholdsowneruntilexplicitrelease; faultsretainowner andneedqualifiednewerepoch, nowraptickets. Receipts callerobligations/notHWproof; no runtimehooks/HW/default change. Next composegate+cooperative setup/mockdispatch. Evidence: evidence/genesys-master-integration-2026-11-20/master-foreground-owner/report.json.

2026-11-20: ConcreteCPU0foreground map complete:16sourcehash/linebindings,7actions; retainedgeneratedmain candidateaftergenesys_kernel_poll. Workeridle snapshot NOTCRI/AUXgrant; whole-session networkdispatchinterlockrequired beforetargetbinding. Settime/buffercallbacks stillpollinsidecall; independentAXI/panic recovery unresolved. No runtimehooks/HW/default changes; retainedsource not livefirmwareproof. Next isolatedforeground ownership/dispatch interlock hostmodel. Evidence: evidence/genesys-master-integration-2026-11-20/master-foreground-map/report.json.

2026-11-20: Cancellationfix933b173 actualCortex-A53/QEMU PASS:9callbackcancelcases/action-send-finalACK x3results,22setup scenarios and11334codec calls; healthy522/lateTSC524turns/max22mockops. Assertion99/forcedhookpanic101 negatives noPASS. Queuedbuild acquiredslot attempt8; preflightfrozeninputs/archive and3ELFhashes verified/noUndefined. Supersedespendingcancellation/targetbinding/queue reports. NoHW/runtime/default changes. Next concreteCPU0/lwIP callbackmapping andremaininglatency/recovery gates. Evidence: evidence/genesys-master-integration-2026-11-20/master-callback-target-execution/report.json.

2026-11-20: Dellcapacity stillbusy after13attempts75; sources29+Rust provenanceunchanged. Boundedone-job userunit genesys-callback-cancel-build-20261120-v1.service active:90x20s capacity-onlyretry,35min cgroupdeadline, SHA256preflightinside slot, compilefailurestop. No duplicatebuild whileactive. Newtargetexecution stillpending/noHW. Next readjobstatus, fetch3ELFs/runhashboundQEMU afterBUILD_PASS. Evidence: evidence/genesys-master-integration-2026-11-20/master-callback-target-queue/report.json.

2026-11-20: Cancellation target job inputs frozen and verified against933b173/allstagedheaders+C+harness+script, originalRustsource hashes+library andupstreamcheckedfixture. Buildpreflight repeatsSHA256 inside sharedDellslot. Twoattempts75busy thisturn; targetbuild/execution stillNOT_RUN, no newexecutioncredit. NoHW/default/runtime change. Next acquirecapacity+3ELFs/QEMU controls. Evidence: evidence/genesys-master-integration-2026-11-20/master-callback-target-binding/report.json.

2026-11-20: Callback cancellation ownership bug fixed: synchronous cancel wins over callbackresult; send/recv no subsequenttransaction/count advancement, repeatedcancel preservesfailure. Nine callbackcases pluspriornative suitePASS; oldcoordinator/oldstepper mutants independentlyrefused (ownership-only stubcodec/UBSan driver). Newtarget build NOT_RUN:3Dellslotattempts75busy; stagedfrozenjob ready. PriorQEMU evidence onlypreviousrevision. NoHW/default/runtime admission. Next targetbuild+hashboundQEMU controls. Evidence: evidence/genesys-master-integration-2026-11-20/master-callback-cancellation/report.json.

2026-11-20: Whole-setup cooperative coordinator actualAArch64/QEMU22cases PASS, healthy522/lateTSC524turns/max22mockops; 11334codec calls. False521turn assertion exits99 and forcedtestpanic101/noPASS. ThreeELFs noUndefined, preexecutionELF/source/reusedRust hashes verified; nativehost regressionPASS. Linux-user/mockMMIO/peer only; noHW/default change. Next callback ownership/cancellation and runtime integration contract audit. Evidence: evidence/genesys-master-integration-2026-11-20/master-setup-cooperative-emulation/report.json.

2026-11-20: Whole-setup cooperativecoordinator22hostcases PASS: healthy522turns/259AUX/260pops, lateTSCAcklastbudget524turns, max1actionORroutestep/turn; mock22busops max. CancelafterTX leavesreply/attempt andpreservesoriginalerror; terminalnoIO. PriorregressionsPASS. NotlwIPtime/AXIhang/ongoingadmission/newAArch64 proof; noHW/default change. Next targetQEMU22cases+assert/panic negatives. Evidence: evidence/genesys-master-integration-2026-11-20/master-setup-cooperative/report.json.

2026-11-20: Incrementalroute+slot/queue/callbackMMIO cooperative15hostcases PASS; healthy257TX/pops in514steps/fakemanagementeachstep, max1transportcallback/22mockbusops. MissingACK/CRC/cancelcuts0/127/255/256 stop, cancelretainsqueuedACK/noIO. PriorregressionsPASS. NotlwIPwalltime/stuckAXI/A53newcode proof; noHW/default change. Next whole-setupcoordinator resumablerouting andexplicitboundedactions. Evidence: evidence/genesys-master-integration-2026-11-20/master-cooperative-transport/report.json.

2026-11-20: Offline runtime integrationcontract freezes7receipts/12sources andexplicitCPU0network/CPU1worker/noHW gates. Blocking257sender refusedforproductionforeground. Separatestepper1029hostcases PASS:max1sendORrecv callback/step, error/cancelnoreplay; priorregressionsPASS. Notcallbackwalltime/lwIPfairness/targetexecutionproof. Next slot/MMIO stepper+cooperativemanagementmock. Evidence: evidence/genesys-master-integration-2026-11-20/master-runtime-contract/report.json.

2026-11-20: Fullcanonical setup actualAArch64/QEMU16cases PASS259send/260pop plus11334codec calls. Assertion99/panic101 negatives noPASS,3ELF noUndefined andpreexecutionhashes verified. Supersedes earlierpending5354bb4. Runner stalePASS invalidation/badhash refusal/priorroute regressionPASS. Mockpeer/MMIO/Linux-user only; noHW/default change. Next consolidatedproductionruntime/ownership/admission contract. Evidence: evidence/genesys-master-integration-2026-11-20/master-full-setup-target-execution/report.json.

2026-11-20: UpdatedAArch64control+star libraryPASS; fullsetup emulatorharness/3variants stagedDell/inputhashesmatch, hostregression+5replyfixture upstreambyteequalPASS. Initial+4bounded slotattempts75busy; harnessbuild/QEMUruns NOT_RUN, no executioncredit. NoHW/default change. Next retryfrozenjob then run --full-setup/101panic/99assertion controls. Evidence: evidence/genesys-master-integration-2026-11-20/master-full-setup-emulation/report.json.

2026-11-20: Fullcanonical setup+slot/queue/callbackMMIO16hostcases PASS; healthy259AUX/260RXpop/16credits,256paths+rank exactbytes. MissingACK/badCRC cuts0/127/255/256 blockstatus/buffer, TSCnegativecontrols retained, priorregressionsPASS. Nopeerapply/TSC/UP/physicalring/A53newcode proof; noHW/default change. Next isolatedtargetcontrolcodec+fullsetupQEMU andnegatives. Evidence: evidence/genesys-master-integration-2026-11-20/master-full-setup-composition/report.json.

2026-11-20: Canonicalfulltable sender257stages/1029hostcases PASS actualupstreamencoder;256paths thenrank1,4faultmodes ateverystage, noreplay. Distinctnexttransaction onlyafterACKsuccess, neverfailure. AllACKs notsatelliteapply/capabilityproof; decodedmock notMMIOcomposition yet. NoHW/default change. Next replace2packet routing action insetupmock withfulltable/259send260pop accounting. Evidence: evidence/genesys-master-integration-2026-11-20/master-star-setup/report.json.

2026-11-20: Canonicaldefault_master(1) 256entry pathencoder CABI/upstreambyte/roundtripPASS; dest0[0,ff..],dest1[1,0,ff..],restinvalid. Legacyzero-taildest1 notfulltable; untouched. Satman no-routing build ACKswithoutapply: noACKcapabilityclaim. NoHW/default change. Next bounded256paths+rank1 sender/faultmatrix beforecomposition. Evidence: evidence/genesys-master-integration-2026-11-20/master-star-table/report.json.

2026-11-20: Hostsetup planner+controlcodec+fixedleafroute+RT+slot/MMIO composition8cases PASS. Premature/wrong/missingTSCAck preventsprogress; Downpreventsbuffer; healthy4AUX/1time/1buffer/5pops. Fullroutingtable stillnotproved, noUPgrant/A53/HW/default change. Generalfixedreplyslot keepsstrictACK wrapper; priorregressionsPASS. Next destination0/1table/rank upstreamreview. Evidence: evidence/genesys-master-integration-2026-11-20/master-setup-composition/report.json.

2026-11-20: RTset_time/bufferinit callbackbackend45hostscenarios ASAN/UBSAN PASS,9mapbindings, percallbackfailures, counterwrap/delta1/nonzerospace/error checks. set_time onlylocalTX; TSCAck separate. Busy0alone notsuccess; gatewarezeroreplyretry/delta>1 refused. Noautomaticcleanup onunknownforcewrite. NoHW/default change. Next fullsetupplanner+codec+route+RT hostcomposition. Evidence: evidence/genesys-master-integration-2026-11-20/master-rt-setup/report.json.

2026-11-20: Isolatedmaster echo/status codec2595hostcalls upstreambyte/C->Rust ABI PASS; fixedEchoReply/TSCAck/Down/OK, CRCbitflip/256validCRCkind/length/capacity controls. ExistingregressionsPASS. NotTSCsync/destinationUP/targetfirmware proof; noHW/default change. Next set_time/bufferspace CSR semantic review+boundedcallback backend. Evidence: evidence/genesys-master-integration-2026-11-20/master-control-codec/report.json.

2026-11-20: Boundedmaster setupplanner29hostscenarios ASAN/UBSAN PASS: link/echo/RTsettime/spontaneousTSCAck/reviewedrouting+rank/status/bufferinit, oneclaim/noautoretry/failclosed eachstage. Upstream order pinned; intentional strictererrorhandling and no prematureUP. Policy-only backend completion notproof, current fixedleaf notwhole table. NoHW/default change. Next isolatedecho/status fixedreplycodec API. Evidence: evidence/genesys-master-integration-2026-11-20/master-setup-sequence/report.json.

2026-11-20: Fullroute+genuinecodec+queue+slot+mockMMIO actualAArch64 execution QEMU PASS63faultpoints/4controls +11334codeccalls. Falsecount assertion negative exits99/noPASS; forcedhook exits101/noPASS. Nativehost regressionPASS; source/ELF hashes bound. Not physicalMMIO/runtime/panicsafety proof; noHW/default change. Next masterdiscovery/TSC/status sequencing requirements. Evidence: evidence/genesys-master-integration-2026-11-20/master-route-emulation/report.json.

2026-11-20: CortexA53 codec actualinstruction execution in QEMU Linux-user PASS11334calls; genuineRust staticELF/noUndefined. Forcedemulatorhook negative exit101/marker/noPASS; notrealRustpanic/boardhandler proof. ACKfixture upstreambyteequal hostregressionPASS, ELF/sourcehash bound. NoMMIO/HW/default change. Next composedroute+callbackMMIO emulator harness. Evidence: evidence/genesys-master-integration-2026-11-20/master-codec-emulation/report.json.

2026-11-20: Fixedleaf codec panic-site review+76807host ABI calls PASS including65536validCRC kind/padding combinations. Size/kind guards precede rawslice/upstreamdispatch; fixedwrites bounded by40/8byte capacity checks. ExistingregressionsPASS. Not formalpanicfreedom/A53execution; unsafepointer/systempanic contract unchanged. NoHW/default change. Next isolatedAArch64 emulatorharness ifexistingtools available. Evidence: evidence/genesys-master-integration-2026-11-20/master-leaf-bounds/report.json.

2026-11-20: Panic ownership review refuses aliasing lab CPU-stall or CPU1 worker panic into master codec. CPU0foreground networking must remain live; panic cannot return as normal transaction error. Diagnostic link guard passes/3mutantsrefused and intentionally requires unresolvedaux_master_panic. No runtime/HW/default credit. Next codec panic-site/input-bound review while system hook remains unqualified. Evidence: evidence/genesys-master-integration-2026-11-20/master-panic-ownership/report.json.

2026-11-20: Dell CortexA53 C object + genuineRust1.87 aarch64 library relocatable link PASS; map source hashes match, encoder/decoder/memset resolved, sole undefinedaux_master_panic. SmallRustbuilt locally offline with existingtarget; Dellslot boundedretry admitted. No executable/startup/runtime/HW/default credit. Next panic/exception ownership dependency review. Evidence: evidence/genesys-master-integration-2026-11-20/master-route-target-link/report.json.

2026-11-20: Composed A53 C object wrapper/script staged on Dell,8input hashes match/local freestanding syntax PASS. Two shared-slot attempts75/busy: compilation NOT_RUN, no object or linkage credit. Dell Rust/Cargo not found on PATH; no installation. NoHW/default change. Next retryslot/collectactual symbols then genuineRust linkage. Evidence: evidence/genesys-master-integration-2026-11-20/master-route-object/report.json.

2026-11-20: Fullhost route+upstreamcodec+queue+slot+callbackMMIO PASS63faultpoints+4controls. Healthy2TX/2RXpop/pathrankACK, exact requestbytes, consumedreplay zeroIO; commit/pop effects beforeerror covered. ExistingregressionsPASS. NoA53/realbus/HW/default proof/change. Next isolatedDellA53freestanding object/linkage/hash audit. Evidence: evidence/genesys-master-integration-2026-11-20/master-full-mmio-route/report.json.

2026-11-20: Callback-only AUX MMIO driver42host scenarios ASAN/UBSAN PASS; generated CSR bindings checked, explicit profile/owner declaration, TX byte length/fences/commit, fixedACK-prefix RX/pointer/exactrelease and every15TX/15RX callback failure tested. Ambiguous side-effect errors poison/no retry. No direct bus/HW/firmware/default change; physical ownership/epoch/callback latency remain unqualified. Next full host route+codec+slot+MMIO composition. Evidence: evidence/genesys-master-integration-2026-11-20/master-aux-mmio/report.json.

2026-11-18: Candidate AUX map generated, direct/crossed AXI map/length/SRAM/hole tests PASS. AUXCSR A0002000..2010, TX A0010000 actual1KiB/nativealiases, RX A0012000 eight1KiBslots. Present-write advances one; error clear/newerror priority; no RXlength CSR. Poll bounds cannot bound hungMMIO; preserve independent recovery. NoHW/default change. Next hostmock MMIO transport/profile/pointer/commit/release faults. Evidence: evidence/genesys-master-integration-2026-11-18/aux-mmio-contract/report.json.

2026-11-18: Slot+route+queue composition12host cases PASS; pre-send backlog/error refuses actualsend without draining, exact send/release accounting, no rank on path failure/replay. Empty snapshot not delayed-ACK proof, commit flag conservative, consumed setup required after timeout. No firmware/HW/default change. Next candidate AUX CSR/SRAM transport binding review. Evidence: evidence/genesys-master-integration-2026-11-18/master-route-queue/report.json.

2026-11-18: Fixed1024byte ACK slot adapter8host cases PASS actualC->Rust decodefirst8,releaseexactlyonce on owned-slot rejection, outputafterrelease, stickyoperationalfailure/no callback retry. Release mock overwrites bytes proving decode-before-release. Realring/MMIO/freshness stillOPEN; noHW/firmware/default change. Next queue/route composition+pre-send backlog refusal. Evidence: evidence/genesys-master-integration-2026-11-18/master-ack-slot/report.json.

2026-11-18: AUX receive contract source review: upstream1024byte slot/ack-on-parser-error; setup mutex not stale-ACK correlation; clear_buffers one receive per link not full drain; upstream TX wait unbounded. Exact8byte ACK decoder needs explicit fixed-slot adapter. Empty queue not late-duplicate freshness proof; no quiet-time bound invented. NoHW/default change. Next host exactly-once slot-release adapter. Evidence: evidence/genesys-master-integration-2026-11-18/aux-receive-contract/report.json.

2026-11-18: Master RoutingAck wire decoder/sequence PASS upstream8byte envelopes,C->Rust,64single-bit CRC failures,null/short/trailing/wrongkind and8stage/mode cases. Duplicate identical ACK accepted across stages: correlation gap explicitly CONFIRMED, not solved. Host-only/noHW/default change. Next upstream receive/drain ownership and bounded freshness contract review. Evidence: evidence/genesys-master-integration-2026-11-18/master-route-wire/report.json.

2026-11-18: Host master routing setup encoder+transaction+mock PASS10stage/mode cases. Path before rank, final-budget ACK, commit-before-send, exact sends and no replay after consumed success/failure. Mock decoded-kind RX only, no stale/duplicate ACK correlation proof. Upstream7vectors/DDMA/leaf regression PASS. No firmware/HW/default change. Next actual ACK wire decode/CRC/duplicate host controls. Evidence: evidence/genesys-master-integration-2026-11-18/master-route-setup/report.json.

2026-11-17: Isolated master routing transaction policy132host scenarios ASAN/UBSAN PASS. TX commit marked before callback, ACK/timeout/malformed/unexpected/late reply fail closed without retry. RoutingAck has no transaction ID; new epoch requires external qualified reset/drain. No transport/runtime/hardware/default change. Next mock transport encoder/policy path/rank composition. Evidence: evidence/genesys-master-integration-2026-11-17/master-transaction/report.json.

2026-11-17: Isolated fixed-leaf routing encoder PASS host C-to-Rust ABI and upstream byte equality, checked kind/value/capacity/canaries. Existing7vectors+DDMA regression PASS. Module host-only, not linked firmware; no hardware/default changes. Next bounded master transaction ACK/timeout policy. Evidence: evidence/genesys-master-integration-2026-11-17/master-leaf-codec/report.json.

2026-11-17: Master AUX source gap inventory complete. Existing C ABI lacks RoutingSetPath/Rank encode despite decode support; TSC needs RT set_time plus unsolicited TSCAck, not an AUX transmit substitute. Lab transport/profile and A53 scheduling/recovery are reusable pieces, not deployed master service. Six gaps recorded; next isolated checked routing encoder/upstream vectors. No HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-17/master-aux-gap-inventory/report.json.

2026-11-17: Startup/recovery consolidation:12 reports and evidence-log hashes verified. Functional reset/progress contract established; hardware NOT ADMITTED: physical timing/CDC, cabling confirmation, restoration qualification, A53 master service, physical GT startup remain open. Old plan implementation_work entries are historical. Next offline master AUX runtime gap inventory. No HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-17/startup-recovery-review/report.json.

2026-11-17: Full-core reset held until RX return PASS phases0/3.80 samples stopped RX/reset held keep admission0/fault0; RX return while reset held remains blocked; single release/abandon opens and80 samples remain healthy. Contrasts early-release timeout requiring second reset. Functional only; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-17/held-reset-rx-return/report.json.

2026-11-17: Full-core HPM1 reset/release with stopped RX fails closed, phases0/3 PASS. RX absent after release relatches progress timeout; RX return alone cannot reopen, second explicit HPM1 reset with fresh edges succeeds. Initial reset-request/automatic-reopen assumptions refused and logs retained. Functional only; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-17/stopped-rx-reset/report.json.

2026-11-16: Full-core stopped-RX/stale-status test PASS at TX phases0/3, baseline/registered regression PASS. Suppressed actual simulated RX edges cause progress fault and admission withdrawal despite vendor status high; RX restart alone cannot reopen, explicit HPM1 reset/fresh reopen succeeds. Functional-only; no HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-16/stopped-rx-admission/report.json.

2026-11-16: Clock-loss diagnostic PASS: four stopped-source sequences plus two missing-lock cases. Edge counters confirm clocks stopped while vendor active/reset-done stay high; PMA withdrawal clears active asynchronously but does not clear reset-done alone. These flags are not clock-progress watchdogs. Model-only; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-clockloss/report.json.

2026-11-16: Delayed modeled PMAready with original TX/RX userclk helpers and UNISIM BUFG_GT six-case PASS. Both held clear -> active0; TX release permits TX while RX remains blocked; RX release permits both done. PMA is externally driven, calibration monitor independent; no physical GT/startup proof or HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-pma/report.json.

2026-11-16: Enabled TX/RX shared PLL reset feedback six-case simulation PASS; successful cases require both reset-done outputs and both PLL reset requests released. Vendor staged SHA checks PASS. GT/PMA statuses modeled/forced, external PMA-to-userclk dependency OPEN; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-shared/report.json.

2026-11-16: Scoped TX PLL-reset feedback simulation six cases PASS. Generated shared CPLL resets via CPLLPD=TXreset OR RXreset; this diagnostic models TX contribution only, RXhelper disabled. P_USE_CPLL_CAL corrected to generated0 (parameter unused in vendor helper). PMA/userclk model and RX contribution remain OPEN; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-feedback/report.json.

2026-11-16: One-way calibrated wrapper lock to original reset helper six-case simulation PASS. Missing lock holds TX reset; userclk inactive blocks ready/done; lock loss clears done without automatic IDLE datapath reset. PLL reset feedback and physical PMA remain unmodeled/OPEN; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-reset/report.json.

2026-11-16: Original calibration wrapper six-case simulation PASS: actual equal TX/RX PLL type2 selects TX and inactive RX lock stays zero at checked edges. Nominal/withheld-divider-ready/missing-lock at DRP delays2/5 pass. Reset-helper/PMA ordering remains OPEN; no HW/default/XDC changes. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-wrapper/report.json.

2026-11-16: Calibration/reset source guards PASS, three connectivity mutants refused. Wrapper USER_CPLLLOCK is RX-lock OR TX-lock; TX-only diagnostic does not establish whole-wrapper masking. Reset helper waits lock/timer before TX reset release and clears reset-done on lock loss. Joint TX/RX/PMA timing remains OPEN; no HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-16/calibration-reset-path/report.json.

2026-11-16: Offline original vendor CPLL status diagnostic: six cases PASS (DRP delays 2/5). Withheld programmable-divider ready blocks completion; missing raw lock fails after restoration; lock withdrawal propagates after success. PMA timeline remains OPEN; no HW/default/XDC change. Evidence: evidence/genesys-master-integration-2026-11-16/cpll-status/report.json.

2026-11-16 originalvendorTXcal C_SIM_BYPASS0/PCIE0 diagnostic PASS for
DRPdelay2/5:15transactions/measured16 each, tempE062 write ->TXSEL101 ->
restoretestwordE000 ->CALDONE; finalUSER010/lock/done. Vendor4SHAstagedmatch.
EmulatedDRP/forcedGTlock+PRGDIVdone/constant125MHz monitor, SIMspeedup; NOT
physicalDRP/GTclock/PMA sequencing or maxsourceperiodproof. NoHW/default/XDC
change. Next maskedUSERCPLLLOCK/resetcontroller PMAdependency+withheldstatus
diagnostic. Evidence genesys-master-integration-2026-11-16/cpll-drp-sequence/report.json.

2026-11-16 TXcal divider source/snapshot reconciled: staticTXPROGDIV0,
vendorDRP03E/E062 intendsdivider20, actualgeneratedCPLL2500MHz ->monitor125MHz.
Unsavedinmemory divider20+TXSEL101/RXSEL010/RXRATE000 derivesTX/RX8ns; original
DCPprepostSHAunchanged. ExplainsunderivedTX101instaticmodel, notDRP/hardware/
fastestactiveproducerproof. Sourceguards/VCOmutantREFUSED; simulationbypass1
noted. Next DRPsave/modify/restore+calcompletion/PMA-userclk-clear sequencing
audit/nonbypasseddiagnostic. NoHW/default/periodoverride/CDCwaiver. Evidence
genesys-master-integration-2026-11-16/calibration-divider/report.json.

2026-11-15 sixGTmode matrix COMPLETE/54requestedpinvalues validated;
missingcase-mutantREFUSED, DCPprepostSHAunchanged. TX0108ns/RXRATE0014ns vs
0008ns; TX000/101 no derivedTXclock (NOT proofclockstops). No activeproducer
maxrate bound/physicalreachability qualification. First Tcl010->octal8 refusal
retained/fixedstringbitselection. No manualperiod/CDCwaiver/HW/defaultchange.
Next TXcalibration programmabledivider/reset and PMA/userclk overlap review.
Evidence genesys-master-integration-2026-11-15/gt-mode-matrix/report.json.

2026-11-15 startupclock sourceguard audit PASS/divider-mutant REFUSED.
CPLL TXoverride101 vs synchronizedUSER; nonPCIe powergood RXRATE001->USER.
Actualadapter externalTX/RXhelperratio1 BUFG_GT CE1/CLR~PMAresetdone; not direct
admitgate. No claim PMA/calibration/mode handover jointly proved; parentbranch
binding/timeline and fastestactiveGrayperiod OPEN. No numericconstraint/HW/
defaultchange. Next finite diagnostic6mode matrix TX000/101/010 RXRATE001/000
withoutperiodoverride or reachability claim. Evidence
genesys-master-integration-2026-11-15/startup-clock-contract/report.json.

2026-11-13 Grayadvance review+2models PASS11.227s; universalquiescence
assumption REFUSED. Actualstats permissiondrop before6 ->samples7,8,8,... tail.
Full HPMCSR reset12/68 succeeds with physicalstatusall0/rx_ready0 under running
modeledclocks. CSR-FIFO updateshandshake/AUX CSRread+packetFSM/statsregistered
permissiveframe; no directglobalGT-notready stopproof. Notphysicalstartupfreq
measurement. No steady8ns boundfromreadiness alone/numericconstraints/HW/default
change. Next GTstartup userclock enable/reset/selector and fastestactiveperiod
review againstCSRadmission. Evidence
genesys-master-integration-2026-11-13/gray-advance-review/report.json.

2026-11-13 actualsourceobject audit16PASS: MultiReg inputs identity14x
GrayCounter.q+2xAuxGrayPointer.gray; one syncowner each, exactstage binding to
287livebits, clockaliases/resetreleaseledger. Instrumentedexport RTL SHA
identical synthesizedretainedbaseline. Sourceincrement0/1+registeredGray reviewed;
notencoderLEC/reset/physicalskew proof. No actualfastestadmittedtransition bound
forstartup/calibration/no numeric8nsconstraints. Next sourceadvance gating and
reset/admission startup review. NoHW/defaultconstraint/adoption. Evidence
genesys-master-integration-2026-11-13/gray-source-objects/report.json.

2026-11-13 16CDC6/287bits exactnetlistbinding PASS: sourceFDRE Q->stage0
FDRE D->stage1FDRE D direct, bothASYNC_REG1. FamilyCSR-FIFO10/AUXring2/
Graystats64x4. DCPprepostSHAunchanged; upstreamGrayCounter/LinkLayerStats SHA
matchprioractualobjectreceipt. Ledger recordsGrayadvance/reset and sourceQ->
firstD maxdelay/busskew requirements; no numericbound/appliedconstraints.
NotencoderLEC/routedCDCsignoff; warningsremain/noHW/defaultchange. Next exact
perfamily transitionclock/reset/provenance review beforeconstraintcandidate.
Evidence genesys-master-integration-2026-11-13/cdc6-bindings/report.json.

2026-11-13 steadyGTmode CDC/clockinteractioncomparison COMPLETE: all2934
paths/severity/source/destination/clocks identical tobaseline. CriticalCDC1=138/
10=13/11=2/13=2572 retained; warnings6=16/15=163. DCPprepostSHAunchanged.
Explicit9case assumptions/no manualclock/blanketwaiver; 8ns reconciliation
notstructuralCDCfix. OOC HD.CLK_SRCunset meansPLclockskew/delayunqualified;
unrouted/startupunqualified. Next multibit16CDC6 Graybindings/skew/maxdelay audit.
NoHW/defaultconstraint/adoption. Evidence
genesys-master-integration-2026-11-13/steady-cdc/report.json.

2026-11-13 retainedDCP runtimeclock diagnostic reconciled: baselineTX6.4/
RX4ns -> sixselector010cases TX8/RX4 -> plus3primitiveRXRATE000 TX8/RX8ns.
DCPprepostSHAunchanged/no save/manualperiodoverride/fullvendorXDC/falsepaths.
DirectRXRATE mode assumption notstartupmux propagationproof; caseproperties
queryunknown recorded, no independentreadbackclaim. First unsupported optional
reportcommand failure retained/fixed. Steadymode only/notphysicalstartup/reset
qualification. Next explicitsteady CDC/clockinteractioncomparison. NoHW/default
constraints/adoption. Evidence
genesys-master-integration-2026-11-13/retained-runtime-clocks/report.json.

2026-11-13 mappedprimitive12positive+4mutants PASS/refused as expected.
Startup-permitting CE inhibition does NOT stop FDSE synchronous SET (Spriority);
it prevents subsequent release. Added startup-permitting S inhibit REFUSED
exactly atcontrolreset ownership handover. Earlier CE-stage expectation refusal
retained/corrected. No physicalCDC/timingqualification. Timingreview: diagnostic
TX6.4ns/RX4ns versus125MHzprofile unresolved, I/Odelays363/132 missing/unrouted.
Next GTselector/rate/sourcebinding audit beforeconstraints; no blindoverride.
NoHW/defaultchange. Evidence
genesys-master-integration-2026-11-13/mapped-handover-mutation/report.json.

2026-11-13 mappedDCP primitive slice vendor12cases PASS: controlstoplow/high
x SYSrun/stop x releaseoffset1/3/6ns; resetretention and coordinatorownsreset
atcontrolrelease, SYSrelease needsSYSedges. FourFDPE/FDSE/LUT2OR/LUT1/VCC/GND
exactcapture, externalrawD forced0. DCPprepostSHAunchanged. CE0mutant REFUSED
atinitialrelease(not handoverstage), OR->AND REFUSEDatasyncassert. Digitalonly/
noSDF/physicalCDCwaiver/HW/defaultchange. Next startup-permitting CE handover
mutant to complete negativecontrol, then physicalconstraint gate review. Evidence
genesys-master-integration-2026-11-13/mapped-reset/report.json.

2026-11-13 exact CEdriver audit PASS: coordinatorFDSE+controlFDPE4/5 CE
uniquely driven by VCC/P REF_NAME VCC; pre/postDCP SHAunchanged. Previous CE1
constantdriver assumption discharged for this DCP, not a routedtiming/CDCwaiver.
Mappedprimitive simulation plan recorded (controllevels/SYSstop/resetoffsets/
CE0 and OR->AND mutants); full primitivepin capture still needed beforebinding.
Next read-only complete primitivecapture/generate vendorbench. NoHW/default
changes. Evidence genesys-master-integration-2026-11-13/retention-ce-drivers/report.json.

2026-11-13 retainedDCP readonly audit PASS/prepostSHAunchanged. ThreePRE
LUT OR functions4assignmentseach, changedLUT REFUSED. CoordinatorFDSE INIT1/
S=controlFDPE5Q; samePLclock; CE net named<const1> only, constantdriver
notcaptured. Discrete handover remainsconditional onCE1, explicitdriverauditOPEN.
FDSE Q evaluator initiallyREFUSED then Q-only alias; realS/C/INIT/CE separate
audit. Not routed timing/glitch/reset/metastability proof; CDC10 retained/no
waiver/HW/defaultchange. Next exactmapped FDPE/FDSE/LUT reset-offset/clockpause
simulation. Evidence genesys-master-integration-2026-11-13/retention-cdc-fanins/report.json.

2026-11-12 retainedrelease+registeredlocalboundary separatefullRTL export/
synth COMPLETE. SameTcl/GT/clocks/init6/noexceptions, no blackboxes. Versus
registeredadmissionbaseline CDC11 4->2 (remainingvendorGT), CDC10 11->13,
CDC9 3->2, otherssame. RetentionOR adds targetreset CDC10; notCDCclean/notwaived.
Emittedwiring audit3releaseassertions resolveORcontrolreset, duplicateSYSreset
statusabsent. NoHW/defaultadoption/physicalqualification. Next readonlynewDCP
retentionPREfanin/LUT/handover audit. Evidence
genesys-master-integration-2026-11-12/retained-local-export-cdc/report.json.

2026-11-12 retainedrelease wrapper fullintegration2tests PASS35.582s:
actualHPMadapters resetepisodes CSR12/68 plus core/codec/link2phases0/3
progress/shapefault injection/HPM1reset/freshabandonreopen. Sixfreshopenings
ready31/rawadmit1/SYSreset0; sampledresetblocks. ExactMultiReg/FunctionalReset,
isolatedFDPEclockstop evidence separate. No combinedfullRTL/CDCdelta yet or
physicalqualification/adoption/HW. Next separate fullphysicalexport retained
release+registeredlocalboundary, wiring audit thenDellCDC. Evidence
genesys-master-integration-2026-11-12/retained-full-integration/report.json.

2026-11-12 reset-retention vendorFDPE4cases PASS after Dellslotfree attempt3:
controlstoplow/high x TXrunning/stopped, externalassert/deassert holdsall5reset/
allowed0; controlreturn coordinatorownsreset/ready0, freshreset/abandonhandshake
andTXreturn required for ready31/open. Earlier SYSstop case alsoPASS. Staged
RTL/bench/runner SHA match. Isolatedfixture only, notfullPS/GT/physicalCDC
qualification/adoption. Next scoped fullintegration/export retainedreleasegroup
substitution and reset/fault tests beforeCDCdelta. NoHW/defaultchange. Evidence
genesys-master-integration-2026-11-12/reset-retention-fdpe/report.json.

2026-11-12 separate reset-retention candidate prepared: release request OR
synchronizedcontrolreset. Defaultfixtureexport byteidentical; narrowtext audit
oneOR+10renames only, two mutants REFUSED. Bench staged on Dell covers control
stoplow/high x TXrunning/stopped, coordinator handover/freshabandon/restart.
Vendor simulation NOT_RUN: sharedslots busy exit75 twice; no owner preemption.
Prior reopening counterexample remains unresolved/notadopted. Next retry staged
job genesys-local-reset-retained-20261112-v1. NoHW/defaultintegrationchange.
Evidence genesys-master-integration-2026-11-12/reset-retention-candidate/report.json.

2026-11-12 vendorFDPE parentreset fixture: SYSstoplow asyncassert/maskedready/
freshrestart PASS, BUT conditional control-stop externalreset reopening reproduced.
AfterOPEN/PLstop/extresetassert/deassert whilePLstopped: controlreset1 but
coordinatorreset stale0/SYSreset0/allowed1. Violates always-live control premise;
localreset candidate adoption REFUSED pending retention qualification. Notboard
fault/fullGTtest. Numeric generated names firstcompile refusal retained/fixed
fixture names only. Next separate release-request OR synchronizedcontrolreset
candidate and stoppedcontrol restart tests. NoHW/defaultchanges. Evidence
genesys-master-integration-2026-11-12/local-reset-parent/report.json.

2026-11-10 separate localSYS-reset+registeredadmission fullintegration2runs
phase0/3 PASS. Six risingallowed transitions onlyready31/rawadmit1/SYSreset0;
everySYSsample localreset1 blocks. Progress/shape injection+HPM1 managedreset/
freshabandon reopen, originalmanifestPASS. FunctionalReset/exactMultiReg not
asynchronousFDPE/clockstop/externalresetproof. Earlier-reopen counterexample
remains/notadopted/noHW. Next vendorFDPE parentreset fixture stoppedSYS/control
and externalPLreset. Evidence
genesys-master-integration-2026-11-10/local-reset-integration/report.json.

2026-11-10 duplicate requestedSYS reset-status path audit: exactXilinx
lowerer omits requestedreset1 (emitsINIT0), alreadyknownmismatch retained.
Separate local-reset-only boundary3tests PASS, explicitparentcontractrequired.
FourMultiReg/GTrequestunchanged; Booleanold=>new but counterexample permit1/
requested1/localreset0 reopensearlier. Not arbitraryequivalent/notadopted.
Initialblocked/localresetdominance/freshadmit hosttestPASS; parent asyncassert/
syncrelease/admissioncontract stillneeds fullintegrationproof. Next bounded
integration/export audit+resetreopen beforeCDCcomparison. NoHW. Evidence
genesys-master-integration-2026-11-10/local-reset-boundary/report.json.

2026-11-10 additional fullintegration phase/trigger4runs PASS49.575s:
phase0/delay1 and phase3/delay0, eachbaseline+registered. Injected progress/shape
fault withdrawal baseline2SYS vs registered3SYS; controltrace added1edge.
Reset0SYSsamples. Priorphase equal2SYS demonstrates phase-dependent cost. Not
exhaustive/detection/physicalworstcase; no accepted latency budget/adoption.
Next remaining reset-request CDC11fanout/INIT mismatch policy audit. NoHW.
Evidence genesys-master-integration-2026-11-10/admission-phase-latency/report.json.

2026-11-10 combined core+codec/link/HPM1 integration baseline vs registered
admission simPASS25.306s, injected stickyprogress/shape faults and managedreset/
freshabandon reopen. ExactMultiReg/FunctionalReset only. Fixed8/14/18ns phase:
bothfaultwithdraw2SYSsamples, reset0; equalobservations do not remove added
controledge or establish worstcase budget. Faultstatesinjected/notdetection
latency. Next phase/trigger sweep+control-edge trace. NoHW/adoption/waiver.
Evidence genesys-master-integration-2026-11-10/admission-integration-latency/report.json.

2026-11-10 separate registered-admission fullsynthCDC comparison COMPLETE:
CDC10 12->11, CDC3 27->28; exact SYS firstD now driven by sampledregisterQ.
Allothercounts unchanged including CDC11critical4. SameTcl/GTIP/clocks/init6;
noexceptions. No physical/timing/latencybudget signoff/adoption/HW. Oneextra
controlcycle includingfaultwithdrawal remains. Next combined fullintegration
fault/reset withdrawal-edge measurement. Evidence
genesys-master-integration-2026-11-10/registered-admission-cdc/report.json.

2026-11-10 separate registered link-admission candidate2hosttests PASS:
64controlconditions+fault/reset episodes, initial0/sample behavior and existing
SYS firstD registration/independentreset/fiveMultiReg wiring. Originalmanifest
PASS. Adds one control edge INCLUDING fault withdrawal; no async kill/pulse
capture/physical latency guarantee. Default integration unchanged/notadopted.
Next separate combined RTL export and full synthCDCdelta. NoHW. Evidence
genesys-master-integration-2026-11-10/registered-admission/report.json.

2026-11-10 admission/reset cone audit PASS: all64 six-Q assignments match
admit & !reset & !progressfault & fresh==2 & !shapefault; changed LUT REFUSED.
Combinational first-stage SYS D remains CDC10/glitch qualification OPEN.
Registered reset Q directly drives TXreset PRE and requested-status first D;
CDC11 fanout and requestedINIT1/loweredINIT0 mismatch remain. FDSE Q-only
evaluator alias adds no set/reset equivalence claim. Next separate registered
admission candidate with explicit added control-cycle/fault latency tests.
No HW/default/netlist changes/waivers. Evidence
genesys-master-integration-2026-11-10/admission-cdc-cones/report.json.

2026-11-10 actual PSCDC5channel AMD FDPE/GSR96depth/resetcases PASS:
PS/TXlow/high x phase0/2 x all/AWonly/Wonly x occupancy1..4; fullbackpressure,
stalediscard and fresh4packed tokens/channel ordered/exact once under separately
delayed consumption, AWbeforeW/WbeforeAW. Transport only, no AXItarget side
effect/transaction pairing/retry proof. PhysicalCDC findings remain open.
Next remaining reset-rearm/admission CDC10/11 netlist cone audit. NoHW/adoption.
Evidence genesys-master-integration-2026-11-10/ps-cdc-depth-matrix/report.json.

2026-11-10 actual GenesysMasterPSCDC five-channel AMD FDPE/GSR sim8cases
PASS: PS/TX stoppedlow/high x phase0/2, ten private async resets, oldtokens
discarded bothdirections, independentfreshAW beforeW, allpacked payload/metadata
exact and consumedonce. Emptyparameter-record XSIM failure retained; exporter
zero-width-only filter fixed. NotfullAXItransaction pairing/fullmaster/physical
CDCsignoff. Next deeperqueues/AW-only/W-only reset-under-backpressure. NoHW.
Evidence genesys-master-integration-2026-11-10/ps-cdc-reset/report.json.

2026-11-10 single LiteX FIFO/AMD FDPE+GSR matrix32cases PASS: stoppedPS/TX
low/high x phase0/2ns x occupancy1..4. Asyncassert/heldcommonreset/private
release requires resumededges/stalediscard/fresh3ordered tokens with backpressure.
Fixed8/14ns periods; not five AXI/fullmaster/physicalCDC signoff. Next actual
GenesysMasterPSCDC five-channel stop/reset/recovery simulation. NoHW/adoption.
Evidence genesys-master-integration-2026-11-10/csr-fifo-reset-matrix/report.json.

2026-11-10 single actual LiteX common-reset FIFO/AMD FDPE+GSR sim PASS:
stoppedPSlow/stoppedTXlow async assertion, held TX reset retains both private
resets; stale token discarded, fresh32-bit exact/consumed once after restart.
First compile timescale refusal retained; corrected declaration only. Not five
AXI channels/full master or physical CDC qualification. Next stop-high/phase
and buffered traffic matrix. No HW/adoption/waivers. Evidence
genesys-master-integration-2026-11-10/csr-fifo-reset/report.json.

2026-11-10 ten CSR common-reset PRE LUT functions PASS, eight assignments
each: PSrelease OR TXrelease OR NOT pl_resetn0. Exact top-level external input
bound; unknown net drivers still refused. Changed LUT mutant REFUSED. Matches
LiteX with_common_rst source OR of source/destination resets. Boolean identity
only: stopped TX/reset high retains common PRE; no new temporal/physical proof.
Next exact FIFO/FDPE simulation with stopped PS/TX and coordinated release.
No HW/waivers/adoption. Evidence
genesys-master-integration-2026-11-10/csr-common-reset-audit/report.json.

2026-11-10 full DCP read-only fanin capture PASS, pre/post SHA unchanged;
16 CDC paths/16 exact destination pins bound. Ten CDC10 PRE endpoints match
five CSR crossing reset pairs; fanin starts PS/TX release plus pl_resetn0.
Other GT-align/admission/grouped-reset/vendor CPLL findings remain OPEN.
Name correspondence/all_fanin not Boolean or sequential equivalence proof.
Next CSR common-reset source/LUT truth audit and stopped-clock policy review.
No HW/adoption/waivers. Evidence
genesys-master-integration-2026-11-10/combined-cdc-fanins/report.json.

2026-11-10 full CDC row accounting PASS: all2935 detailed entries match eight
summary groups; truncation mutant REFUSED. Name-only triage retains severity:
16 CDC10/11 selected for reset/fanout review, including vendor GT paths.
No source-name waiver or physical CDC credit. Next read-only synthesized DCP
fanin/endpoint mapping for these16; preserve DCP hashes. No HW/adoption. Evidence
genesys-master-integration-2026-11-10/combined-cdc-triage/report.json.

2026-11-10 combined full logic synthesis COMPLETE; full CDC NOT CLEAN.
CDC1=138, CDC10=12, CDC11=4, CDC13=2572 critical; CDC6=16/CDC15=163 warning.
No timing exceptions. No_clock/multiple_clock/unconstrained_internal_endpoints0;
PS boundary no_input_delay363/no_output_delay132 remain open. No blackboxes;
DCP hash recorded. Isolated reset clean report does not qualify this assembly.
No HW/default adoption/deployment. Next critical endpoint classification. Evidence
genesys-master-integration-2026-11-10/combined-synth-cdc/report.json.

2026-11-10 separate combined RTL/vendor IP elaboration on Dell PASS: zero
errors/critical warnings/unresolved blackboxes. Warning counts compared with
masked baseline in report; retained without waiver. Exact RTL/Tcl/IP hashes
recorded. RTL elaboration only, no logic synthesis/CDC/timing/physical signoff.
No HW/default adoption/deployment. Next full combined diagnostic logic synthesis
and CDC/reset-topology inspection without broad timing exceptions. Evidence
genesys-master-integration-2026-11-10/combined-rtl-elab/report.json.

2026-11-10 combined reset narrow policy/topology audit PASS; three mutation
refusals: wrong group, ungated registered admit, removed external reset.
Three release groups/common request; management/control external PS reset only;
all emitted FDPE pairs INIT1/two-stage topology checked. Registered outputs add
one control edge; earlier bounded full-HPM tests are not arbitrary-request or
sequential equivalence proof. No physical timing/CDC credit/HW/adoption. Next
combined full RTL vendor elaboration on Dell. Evidence
genesys-master-integration-2026-11-10/combined-reset-policy/report.json.

2026-11-10 separate combined grouped/registered/masked RTL export PASS.
Parent SYS/rio/rio_phy driver identity equals PHY TX; missing reset-policy flag
REFUSED. Semantic policy audit and full vendor elaboration remain pending.
No adoption/HW/deployment. Next baseline reset-topology/latency audit. Evidence
genesys-master-integration-2026-11-10/combined-physical-export/report.json.

2026-11-10 combined groupedTX+registered/masked reset: two full HPM/CSR tests
PASS (27.487s), actual adapters/exact XilinxMultiReg two reset episodes, CSR12/68;
bad WLAST, independent management, held-request refault and withdrawal/recovery.
Scoped test substitutions only; original manifest PASS. Functional reset model
here; separate FDPE/isolated CDC evidence is not full-system physical signoff.
No default adoption/HW/deployment; hold. Next separate combined physical RTL
export with explicit common-TX identity/reset-policy validation and baseline audit.
Evidence genesys-master-integration-2026-11-10/grouped-registered-full-hpm/report.json.

2026-11-10 grouped+registered/masked isolatedreset synthCDC9Info+3resetInfo,
0Critical/Warning/sameTcl+testclocks/noexceptions.6FDPE/3physicalgroups removes
sharedTXresetfanout findings inTHISresetonlydesign. NotfullFPGA/physicalCDC/
route/reset/timingqualification; commonclock/policyparentproofstillrequired.
Next combinedvariant testonlyfullHPM/CSR latency/recovery/admission. No adoption/
production/HW/cap;hold. Evidence
genesys-master-integration-2026-11-10/grouped-reset-cdc/report.json.

2026-11-10 separateGroupedTX+registered/masked reset2hosttests+5logicaldomain
FDPE/GSRsimPASS. Threephysicalgroups PS/TX/RX→5logical,6FDPE; SYS/rio/phy shared
ready/reset. ExportexactclockSignalidentity checked/explicitresetpolicy required;
missingconfirmationsREFUSED. PS/TXaloneblocked/RXfresh>=6opens. CDC11improvement
UNMEASURED/notproduction/physicalproof. Next identicalsynthTcl/clocks/CDCcomparison.
NoHW;hold. Evidence
genesys-master-integration-2026-11-10/grouped-reset-candidate/report.json.

2026-11-10 registeredreset/status isolatedsynth COMPLETE:CDC10zero but3Critical
CDC11 remain,13CDC3Info+2CDC9Info/noexceptions/exactsameTcl+clocks. Criticals
coordinatorresetQ→FDPE2/6/8PRE allTXclock (SYS/rio/phy separate resetreleasecopies).
NotCDCclean/notwaived/notphysicalqualified. Next separatecommonTXgrouprelease
candidate withexplicitclock/resetpolicyproof; PS/RX remainseparate. No adoption/
production/HW;hold. Evidence
genesys-master-integration-2026-11-10/registered-reset-cdc/report.json.

2026-11-10 separateRegisteredReset/status candidate host+5domainFDPE/GSR sim
PASS.3controlFF resetINIT1/admit0/abandonready0, oneaddedcontrolcycle; commands
readregisteredstatus/releasesuseregisteredreset, level-heldrequestrequired.
StoppedTX/RX maskclear, PS/TXaloneblocked, RX>=6fresh edgesalladmit. Default/
productionunchanged/notadopted, CDCimprovementUNMEASURED/fullHPMbudgetOPEN. Next
samesynthTcl/clocks CDCcomparison/noexceptions. NoHW;hold. Evidence
genesys-master-integration-2026-11-10/registered-reset-candidate/report.json.

2026-11-10 readonlybothDCPfanincapturePASS/preposthashsame. LocalLUTtruthaudit
8criticalcones equal allQcutpointassignments(up to256); admitincludesall5readybits/
FSM/request, representative source difference explained notglobalLEC.5firstFDRE
Dsame/CE1, Roriginal0 vs maskedlocalresetFDPEQ.2mutantsREFUSED. CriticalCDC10
RETAINED/no physical/metastability/timingproof. Next separatelocalregistered
controlreset/status candidate with explicitaddedcycle andbaseline. NoHW;hold.
Evidence genesys-master-integration-2026-11-10/reset-cdc-fanins/report.json.

2026-11-10 originalsynthsameTcl/testclocks COMPLETE:5CDC3Info/8CDC10Critical,
masked10Info/8Critical. Clock+destinationcriticalsets equal butstrictsourcesREFUSED:
7/8source rowsmatch; admitstatusrepresentative sourceoriginalreadybit2 vsmasked
bit3. No fullconeequivalenceclaim. RegREF/INIT/ASYNCinventorysame afterknownnames,
noexceptions/maskedregenbyteidentical. Next readonlyexactDCPfanins D/R/PRE/admit
allready compare beforefix/waiver. No physical/HW;hold. Evidence
genesys-master-integration-2026-11-10/reset-original-cdc/report.json.

2026-11-10 isolated5domainmaskedreset logicsynth COMPLETE/CDCNOTCLEAN:10CDC-3Info,
8CDC-10Critical (3control→mgmtfirstD,5control→targetFDPE_PRE). Noexceptions; diagnostic
independentclockroots8/10/8/14/18 notactualsharedPSaliasqualification. Maskedready
pathsInfo notwaiver/physicalproof; no attributionallcriticaltonewmask. StagedRTL/
Tclhashmatch/DCPprivatehashreceipt. Next originalsynthsameclocks/endpointcomparison
beforefix. No production/HW;hold. Evidence
genesys-master-integration-2026-11-10/reset-five-cdc/report.json.

2026-11-10 separateMasked guardedRTL/vendorIPelabPASS exit0/180s/max4/sharedslot.
Stagedtop/export/Tcl/XCIhashesmatch;0errors/critical/blackboxes.211reportedwarnings
same6groups asoriginalguarded,100messagecaps/vendorCPLLpriority retained/notwaived.
RTLonly/no logic synthesis/CDC/timing/PSprimitive/pins/deploymentcredit. Next
isolated5domainreset synth+reportCDC/testclocks/no broadfalsepaths. NoHW/cap;hold.
Evidence genesys-master-integration-2026-11-10/masked-rtl-elab/report.json.

2026-11-10 separateMasked guardedRTLexport+deltaauditPASS:5maskDexpressions,
10syncreg renames,5provenunusedgeneratoraliases only; allotherRTLtext+6inits
identical baseline.4auditmutantsREFUSED/originalmanifestPASS(baselineonly/no
variantattestation). InitialinventoryoperatorhashTypeError retained; Signalonly
objectlookupfix/no inventedorigin. NotseqLEC/physicalCDC/adopted. Next bounded
DellRTL/vendorIPelab exactseparateexport. NoHW/runtimecapFALSE;hold. Evidence
genesys-master-integration-2026-11-10/masked-rtl-export/report.json.

2026-11-10 separateMaskedReady testonlysubstitution fullHPM/CSR2testsPASS:
actualPSadapter guarded2episode reset/12then68 withXilinxMultiReg, acceptedAW+
badWLAST managementfault/reset/refault/withdraw/fresh12/noB30. Scopedpatchonly;
originalclass/default/8sourcemanifestunchangedPASS. AsyncresetFunctionalReset in
HPMtests, primitive/stoppedclock evidence separate/notcombinedphysicalproof.
Next separatelylabelledguardedRTLexport+sourcebindings/deltaaudit thenDellRTLelab.
No production/HW;hold. Evidence
genesys-master-integration-2026-11-10/masked-ready-full-hpm/report.json.

2026-11-10 separate5domainMaskedReady exactXilinx/AMD FDPE/GSR digitalPASS.
PS/sys/RX/rio/phy: stopTX+RX/reset ack0withoutedges; freshabandon releasesrequest;
PSonlyready1/reset30/admit0; TXreturn ready27/reset4/admit0; RXreturn>=6edges
allready31/reset0/admit1. Management/control live commandhandshake, NOTMMIO.
Idealconditionalclock/notactualGT/physicalCDC/notadopted. Next testonlysubstitution
infullguardedHPM/CSR, preserveoriginal/manifest. NoHW;hold. Evidence
genesys-master-integration-2026-11-10/masked-ready-five-domains/report.json.

2026-11-09 separateMaskedReady AMD FDPE/GSR12case matrixPASS: Bperiod6/18/26ns
×phase0/2×stoplow/high; originalcandidateRTLreused. Ack0withoutclock/freshabandon
requestrelease/admit0whileBstopped, naturalconditionalclockreturn and>=6freshB
edges beforeadmit. Two-target/idealconditional/notGTHphysical/exhaustiveCDCproof.
Notadopted; next optin5domaincomposition/live management/freshallacks. NoHW;hold.
Evidence genesys-master-integration-2026-11-09/masked-ready-matrix/report.json.

2026-11-09 separateMaskedReady candidate exactFDPE/GSR digitalPASS/notadopted.
ASTaudit onlyMultiRegsource ready→ready&~localreset; originalunchanged. StoppedB
ack0 withoutedge, freshabandonment releasescoordinatorrequest/admitstill0; clock
returnsnaturally underconditionalresetdependency, >=6Bfirstedges beforefreshadmit.
Originalstallbaseline retained. Two-target/conditionalidealmodel, physicalCDC/
reset/GTproofOPEN. Next phase/frequency/high-lowstop matrix thenoptin5domain
composition. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/masked-ready-candidate/report.json.

2026-11-09 conditionalreset-clock circularwaitREPRODUCED withFDPE/GSR: after
OPEN/Bstop/reset oldreadyB1; externalstopremoved butmodelclockrequiresresetlow,
2000nsadmit0/reset1 persists. NOTactualGT/physicaldeadlockproof. SourceGTresetall
FSM heldBRANCH whileinputhigh; clockavailabilitynotindependent. No forcedHWbypass.
Next separateackclearwithouttargetedge candidate, freshpostrestartrelease required,
compareoriginalin sameconditionalenvironment. Productionlogicunchanged/noHW;hold.
Evidence genesys-master-integration-2026-11-09/reset-clock-dependency/report.json.

2026-11-09 integrated2targetcoordinator exactFDPE/GSR digitalPASS onDell.
InitialBstop blocksadmit; restartfreshacks opens. StopBafterOPEN+reset asserts
Bresetasync BUTlocalready remains1(syncresetconsumer); coordinatorholdsRESET
closed untilBmanuallyresumes/clearsoldack/freshrelease. Initialtestwrongasyncack
assumptionFatalretained/expectationcorrected/noRTLchange. NotautonomousGTproof:
next audit reset→GT/userclkstop→readyclear circularwait; clockrestartavailability
OPEN. No physical/HW/waiver;hold. Evidence
genesys-master-integration-2026-11-09/reset-coordinator-primitives/report.json.

2026-11-09 resetRTLmap18synchronizers/36FDPEPASS: eachpairINIT1/sameC/PRE/
D0→metaQ→domainreset. Management/control externalplreset only,5release domains
sharedcoordinatorrequest,5FIFOclockpairs commonassertion. ExactRTLsameDelltop.
No physicalreset/recoveryremoval/timingproof; GTstatussourcesOPEN. Next integrated
coordinator/releases AMD FDPE/GSR sim stoppedtargetclock. NoHW/exception;hold.
Evidence genesys-master-integration-2026-11-09/reset-endpoints/report.json.

2026-11-09 exactXilinxAsyncResetSync2FDPEINIT1 AMDunisims/glbl simPASS.
Stoppedlow/high asyncassertwithoutedge, deasserthelduntil2resumedrisingedges.
InitialtimescaleREFUSED preexecution retained, testmetadataonlyfixed. Isolated
digital/no metastability/recoveryremoval/physicalproof. Next fullguardedFDPE/source/
resetdistribution mapping before integratedprimitive sim. NoHW/cap;hold. Evidence
genesys-master-integration-2026-11-09/reset-sync-primitives/report.json.

2026-11-09 fullguardedactualHPMadapter/CSR defaultvsEXACTXilinxMultiReg2tests
PASS. Twoepisodes HPM1identity/reset/release, HPM0profile/length0/new12then68
readback. Initdiscrepancy remains/notchanged, didnotbreaktestedscenarios, notglobal
startup/faultproof. AsyncResetSync stillFunctionalReset, idealclocks/noFDPE/GSR/
physicalcredit. Next originalXilinxresetlowering AMDprimitive sim stoppedclock
assert/resume-release. NoHW/deployment/capability;hold. Evidence
genesys-master-integration-2026-11-09/full-xilinx-multireg/report.json.

2026-11-09 defaultvsEXACTXilinxMultiReg startup2episode2testsPASS. Initial
managementresetstatus0vendor vs1default explicitlychecked; first32cycles admit0/
boundaryclosed/codecreset1, thenfreshhandshake releases. Newrequestcloses/stale
abandonment1refused/freshlowhighreopens. Mismatchstillpresent/notwaived, noearly
admit inthissmallcompositiononly. AsyncresetFunctionalReset/noFDPE/GSR/physical
proof. Next fullguardedHPM roundtrip exactlowering. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/xilinx-multireg-startup/report.json.

2026-11-09 mapped49MultiReg RTLinput/output/stages and23clockaliases toPS/TX/RX.
RTLhash remainsDelltop. Found3requestedreset1 vsactualXilinxloweredregisterinit0:
managementrequest->control/coordinatorreset->management+SYS. Existingbackendomits
resetargument; no change/waiver. Functionaldefaultsim maydiffer. Requirementsledger
ONLY/no numericbound/falsepaths. Next exactlowering startup/resetadmissionsafety
model. No netlist/physicalCDC/constraintcredit/HW;hold. Evidence
genesys-master-integration-2026-11-09/cdc-endpoints/report.json.

2026-11-09 CDCprovenance:4wide64actualMultiReg inputs identitymatch upstream
LinkLayerStats registeredGrayCounter.q. Two64bitsourceencoding testsPASS including
nearwrap/pauses. Sevenunknownsets explicitobjectreviewed:spreadinternalinit0,
controlFSMreset/admit,GTHrxdone/RXactive. Inferenceincomplete/physicalskew/reset/
statusOPEN. RTLidenticaltoDelltop. No exceptions/HW. Next Grayendpoint/privateFIFO
clockalias mapping+constraintrequirements ledger. Hold. Evidence
genesys-master-integration-2026-11-09/cdc-provenance/report.json.

2026-11-09 preloweringguardedCDCinventory:49MultiReg(all2stage),18resetSync,
4wide64transfers/7unknownknown-originsets. Conservativecomb-originpropagation
INCOMPLETE/no physicalCDCendpointqualification. ExportRTLhash EXACTDellguarded
elabtop unchanged. ClocksourcecontractPS/control/managementplclk0,TXsys/rio/phy,
RXrtio_rx/align; privatealiases open. No exceptionsgenerated. Next upstream64bit
stabledata/handshake audit andunknownoriginresolution. NoHW/physicalcredit;hold.
Evidence genesys-master-integration-2026-11-09/cdc-inventory/report.json.

2026-11-09 Dellguardedcandidate RTL+vendorIPelabPASS exit0/180s/max4/sharedslot.
Exactstagedtop/export/Tcl/XCIhashesmatch,0errors/critical/blackboxes.211reported
warnings same6groups asunguardedv2; unusedwarningcaps100each/vendorCPLLpriority
retained/notwaived. RTLonly/no logic synthesis/PSprimitive/pins/timing/CDC/
clockstartupqualification/deployment. Next actualguardedCDCinventory/constraints
review. runtimecapFALSE/noHW/hold. Evidence
genesys-master-integration-2026-11-09/guarded-rtl-elab/report.json.

2026-11-09 optionalguardedintegrationexportPASS with3tests actualPSschema,
default+guardedHPM/reset/CSRroundtrips. Explicitoptinonly; HPM0shape/drain+progress,
HPM1optionalROfault, effectiveadmitcrossings, nofault->resetfeedback. SevenRTL/init
hashes+manifest+assemblysources bound. NoPSprimitive/pins/newVivadoelab/timing/
physicalqualification/deployment; runtimecapFALSE/hold. Next boundedDellRTLelab
exactexportwithvendorGTH. NoHW. Evidence
genesys-master-integration-2026-11-09/guarded-export/report.json.

2026-11-09 versionedofflineinterfacemanifest8sourcebindings consistencyPASS,
11mutationsREFUSED incldeployment/runtimecap/offset/reset/retry/sourcehash.
Actualgateware+C BASE/ID/statusoffset agree. TEST_FIXTURE_ONLY_NOT_DEPLOYED,
runtimecapFALSE/no deployedimagehash/signature/attestation. DoesnotgrantMMIO or
physicalqualification. Next isolatedguardedintegrationexport/exacttopbindings
beforeofflineelaboration. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/interface-manifest/report.json.

2026-11-09 DellA53recoverywrapper compilePASS REL/AArch64entry0/noUND, five
source+objecthashmatch. Host24cases/17failurepoints rerunASanUBSan with exact
reset/releaseattemptflags matching sideeffect-before-error commandwrites. Flags
notprovenresetstate/rollback; no linkedfirmware/execution/coreassignment/physical
MMIOproof. Next versionedofflineinterface manifest for optionalstatus/shape/reset
obligations/exactsources beforeadoption. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/a53-recovery-object/report.json.

2026-11-09 portable recoveryhostmodel24cases/17callbackfailurepointsPASS
ASanUBSan. Manifestcap+explicitabandoned/withdrawn required beforeMMIO; zero
diagnosticdoesnotbypassreset; assert/status0/release/status sequence, no target
access/retry/cleanupwrite. Persistentfaultblocksrelease; postreleasefaultreturns
failure/releaseattempted. shape_validinvalidatedbeforemutations/failedreads.
Acknowledgements callerobligations/notdetection, callbacksnotboundblockedMMIO,
OKnotphysicalready/outcomeproof. Next DellA53compile/receipts. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/a53-shape-recovery/report.json.

2026-11-09 Dell CortexA53 optionalshape accessor freestandingcompilePASS.
ArmGNU13.2.Rel1/-O2/WallWextraWerror; AArch64RELentry0/newwrapper emitted/noUND.
Four source+retrievedobject hashesmatchDell. No linkedfirmware/execution/core
assignment/MMIO/HWproof. Next hostrecoverysequence model: manifestgatedstatus/
explicitabandonment-reset, no zero-status permission or targetretry. NoHW;hold.
Evidence genesys-master-integration-2026-11-09/a53-shape-object/report.json.

2026-11-09 portableC gr_shape_status13hostcases +20resetregressionPASS with
ASan/UBSan/WallWextraWerror. Readonly identity/status, explicitcapability1 from
exactmanifest required: sharedGR_ID cannotdiscoveroptionalregister. Absentcap no
MMIO; readfail/reserved/profileinvalid leaveoutputunchanged/no retry/no writes.
Zerosample notadmission/outcomeproof; callbackblockedMMIOnotbounded. Next Dell
A53relocatablecompile/symbol/hashcheck. No firmwareexecution/HW;hold. Evidence
genesys-master-integration-2026-11-09/a53-shape-status/report.json.

2026-11-09 fullCSR/dualHPM badWLASTafteracceptedAW +badAWregression2testsPASS.
AWaccepted/nonidle/noB; W68/last0 READY0/notforwarded/length0. HPM1fault/reset
live; heldbadWrefaults onreopen. Withdraw+sharedreset/freshacks/progress yields
noB30/read0/new12/fault0, no stalehalf. Testlocal/twoinitiators/notproduction/
physical/samehungCPUproof. Next portableA53optionalstatus/API abandonment-reset
model, no targetretry/outcomeinference. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/full-bad-wlast/report.json.

2026-11-09 fullCSR/AUX/dualHPM shapeguard+optionalstatus3testsPASS. AWsize1held
READY0/notforwarded/length0; independentfullAXIHPM1identity/fault+12/reset live.
Resetclear/heldAWrefault; withdraw+explicitreset/freshprogress staysclear, noB30/
read0/write12/read12. Optionalfaultforwarding defaultNone, enabledtestfixtureonly;
no productionphysicalassemblychange/samehungCPU/physicalCDC/resetproof. Next
fullpath badWLASTafteracceptedAW/recovery/no stalepair. NoHW;hold. Evidence
genesys-master-integration-2026-11-09/full-shape-fault/report.json.

2026-11-09 optionalmanagement ROshape-fault BASE+12 syncedbit0 PASS4tests;
default3registeraperture regressionPASS. Unequal8/14/22 clocks, blockedmalformed
AWsize1 whileidentity/resetaccessible, statuswriteSLVERR. Resetclears thenheld
invalidVALID refaults afterreopen; requesterwithdraw+explicitreset/freshhandshake
staysclear. Optionalonly/notproductiondualHPMwired, nofullHPM/CSR/physicalCDC/
hungCPUproof. Next isolatedfullHPM+CSR shapeguard/statusrecovery. NoHW;hold.
Evidence genesys-master-integration-2026-11-09/shape-fault-management/report.json.

2026-11-09 isolatedshape guard2tests/9badclassesPASS: eligibleinvalidAW/AR
len,size,align,lock/burst orWLAST blockedbeforeaccept/forward, stickyfault.
AcceptedAW companionW stilldrains despiteindependentARfault; pendingBVALID/ID
retained8cycles. READY0backpressure NOT AXIerrorresponse; maywaitindefinitely
untilabandonment/coordinatedreset. Faultonlysignal/notmanagementmapped yet.
Next independentmanagement synchronizedfaultstatus/reset test. No fullCSR/
formal/physical/production/HW;hold. Evidence
genesys-master-integration-2026-11-09/shape-guard/report.json.

2026-11-09 drain concurrentoneR+oneW PASS Bfirst/Rfirst with7cycle independent
backpressure, exactID/data/RESP andidleuntilbothcomplete. Sevennegative shapes
AW/ARLEN1,SIZE1,ADDR3,WLAST0 forwardedunchanged: no shapeenforcement, nothandling
PASS or genericHPMadmission. 3tests total. Next preacceptshapeinterlock/sticky
managementfault/explicitreset preservingacceptedhalves andresponses. Directed
modelonly/noformal/production/physical/HW;hold. Evidence
genesys-master-integration-2026-11-09/drain-concurrent-shape/report.json.

2026-11-09 drain directedmatrixPASS:10tests including24 AW/Worder×gap0/1/13×
stall1/2/7/19 combinations. Upstreamchanges afteracceptance do notcorrupt buffered
address/id/user/prot/cache/data/WLAST. Pairingtarget coordinatedreset AWonly/Wonly
usesfreshpair12;4unilateralnegativecontrols stillreproducestale mix/stall. Finite
directedmodel/notexhaustive/formal/actualCSRresetproof. Next concurrentR/W and
unsupportedtransfer shapecontractenforcement. No production/HW/physicalproof;hold.
Evidence genesys-master-integration-2026-11-09/drain-order-reset-matrix/report.json.

2026-11-09 independentreset negativecontrols4PASS (smallAW/Wpairingtarget,
NOTrealCSR): bridge-onlyreset afterAW mixesoldaddress/newdata; afterW mixes
newaddress/old68data. Target-onlyreset leavesfirsthalfsent inbridge butforgotten
in target, complementaryhalf stalls/noB/nonidle. Deliberatecontractviolations,
not recoveryPASS. No automaticunilateralreset detection/rearmrefusallogicadded.
Coordinatedresetrequired. Next widerAW/W/backpressure/stop/coordinatedepoch
scoreboard. No production/HW/physicalproof;hold. Evidence
genesys-master-integration-2026-11-09/drain-reset-negative/report.json.

2026-11-09 fullCSR/dualHPM AWonly and Wonly coordinatedreset2testsPASS.
Partialdrainnonidle/noB/noCSRcommit; RXfault+restartaloneblocked, HPM1read/reset
live, explicitabandonment+sharedPS/targetreset+freshacks/progress restores.
No staleB30cycles/read0/newwrite12/read12 (oldW68 notmixed). FunctionalReset/
twoinitiators/singlebeatonly, not independentreset/physical/firmwarerecovery.
Next negativecontrol bridge-only/target-only resets and uncoordinatedrearmrefusal.
No production/HW;maintenancehold. Evidence
genesys-master-integration-2026-11-09/partial-drain-reset/report.json.

2026-11-09 fullCSR/AUX/dualHPM progressfault+drain 4testsPASS (testlocal).
Integration caught payload-onlybuffer missingWLAST/AXIID: committed68/native17
butnoB; fixed full first/last/payload/param retention and strengthenedtests.
PendingBVALID/ID/RESP retained12cycles onRXfault; newrequestsblocked/HPM1live,
restartaloneblocked, explicitabandonment/reset/freshprogress/no staleB/new12PASS.
PriorisolatedPASS didnotqualifymetadata. Singlebeatcallercontract/notproduction/
formal/physical. Next AWonly/Wonly explicitreset no stalehalf mixing. NoHW;hold.
Evidence genesys-master-integration-2026-11-09/axi-drain-integration/report.json.

2026-11-09 isolatedsinglebeatAXIdrain 3directedtestsPASS: AWfirst/stop/W,
Wfirst/stop/AW, ARpending/stop/R. Bufferedrequests keepVALID untilhandshake;
responsesunmaskedwhile stopped; no newtransactions afterdrain. Callerrestricts
aligned32bit/len0/WLAST1 (not hardwareenforced), one read/write outstanding.
No finite drainbound ifmissingpartner/response; explicitabandonment+coordinated
reset required, no retry/cancel. Not integrated/protocolformal/physicalqualified.
Next fullCSR/dualHPM progressfault composition +partialwritereset. NoHW;hold.
Evidence genesys-master-integration-2026-11-09/axi-drain-model/report.json.

2026-11-08 progressfault/fullAXI testlocal containment/recovery PASS; production
AXIinterruption REFUSED. Actual CSR/AUX/PSCDC+dualHPM, committedlength68/native17,
unacceptedB thenRXschedulerstop: outergate blocks5channels, innerBVALID1 hidden,
managementread/resetwrite live, RXrestartaloneblocked, explicitreset/freshprogress
reopens/no staleB/fresh12PASS. Withdrawing externalBVALID before handshake/reset
is NOT AXIprotocolqualified and outside existinggate in-flightcontract. Do not
adopt wiring. Next stop-newrequests/drainresponse/resetcontainment states and
partialAW/W tests. No samehungCPU/rollback/retry/physicalproof/HW;hold. Evidence
genesys-master-integration-2026-11-08/progress-axi-fault/report.json.

2026-11-08 progressmonitor+reset/domainacks/linkboundary testcompositionPASS,
6functionaltests inclmonitorregression. effectiveadmit=coordinatoradmit&progress;
monitorrearm=coordinatorreset; fault DOESNOT drive reset (prevents self-clearing
fault/rearm feedback). Stalehighstatus RXstop closesboundary, restartalone stays
blocked, explicitrequest+freshabandonment+RXrestart+freshacks/progress reopens.
Testlocalwiring/codecinterface/FunctionalResetonly, nofullAXI/packet/physicalproof.
Next full5channelAXIgate+independentmanagement outstandingresponsefault test.
No productionRTL/HW/constraints;maintenancehold. Evidence
genesys-master-integration-2026-11-08/progress-reset-composition/report.json.

2026-11-08 isolatedRXprogress monitor 5functionaltestsPASS. Singleoutstanding
toggle challenge/echo through two MultiRegs; two completions afterrearm drains
oneoldreply beforefreshprogress. SYScontrol8ns/RX4,8,10,14; absentstartup/actual
schedulerstop/boundedfault/stickyrestart/rearmstopped/freshrestart tested. Fixed
expiredage retainedat rearm; rerunPASS. Timeout32 is modelonly; parentcoordinated
resetepochs required/no independentRXresetwhileadmitted. Notwired production,
noGT/CDCphysicalproof. Next monitorfault+reset/admission composition. NoHW,
maintenancehold. Evidence genesys-master-integration-2026-11-08/
rx-progress-model/report.json.

2026-11-08 original vendor userclk RX helper + AMD unisims BUFG_GT sim PASS.
Actualratio1/contents0, ideal125MHz source: active rises, staysHIGH with output
edges stopped80ns, reset clears without source edge, release waits for restart,
then active rises. Not a clock watchdog. Existing pinned GCCimage/sharedslot,
no sharedruntime modification. No GT/physicalreset/CDC/timing proof. Next isolated
independentcontrol progressmonitor/stickyadmissioninterlock with explicitrearm
candidate; no productionadoption/HW/constraints,maintenancehold. Evidence
genesys-master-integration-2026-11-08/userclk-vendor-sim/report.json.

2026-11-08 staleRX reset/admission functional composition PASS (3tests).
Actual coordinator+domainacks+distributedresets+boundary, SYS/control live while
RX/releaseRX scheduleredges suppressed. Negativecontrol admits remain high with
stale all-ready/status: NO clockloss autodetection. Explicit request closes both;
fresh abandonment cannot reopen until RXrestart clears ack and fresh release
completes. Codec interface-only/FunctionalReset, no physicalasync/packet/firmware
recovery proof. Next vendoruserclkactive stopped-source sim and independent
clock-loss interlock requirement. No productionRTL/constraints/HW;maintenancehold.
Evidence genesys-master-integration-2026-11-08/stale-rx-reset/report.json.

2026-11-08 original vendor powergood digital helper simulation PASS on Dell,
existing isolated GCC image reused by exact imageID; shared runtime unchanged.
Explicit integerPCIE0 matches parent (standalone stringFALSE default bypassed;
initial fatal retained). Startup001/runtime000/user-change/stoppedRX stale-done/
first-edge-clear/restart PASS. Runner now requires successmarker and rejectsFatal;
xsim exit0 alone is insufficient. Ideal clocks/helper only, noGT/physical/CDC proof.
Adapter does not use powergood as sole readiness; rxactive is not a watchdog.
Next reset/admission stale-status/clock-stop audit; no constraint adoption/HW,
maintenancehold. Evidence genesys-master-integration-2026-11-08/
powergood-vendor-sim/completed-report.json.

2026-11-08 vendor powergood source audit: actual delay enabled, userRXRATE000/
mode0; startup001/mode1. Internal FSM asynchronously clears on powergood loss,
but exported done/mux select updates only on RX clock edge: stopped RX can retain
stale done (SOURCE INFERENCE, not simulation/hardware proof). Original vendor RTL
xvlog/static elaboration PASS after versioned module-name correction; simulation
NOT_RUN because container /usr/bin/gcc absent. Raw failures retained. No runtime
constraint adoption. Next isolated GCC simulator environment + unchanged-vendor
bench, then reset/admission dependency audit. NoHW; maintenancehold. Evidence
genesys-master-integration-2026-11-08/powergood-vendor-sim/report.json.

2026-11-08 direct primitive RXRATE000 diagnostic reconciles RXOUTCLK/PCS to8ns,
TX8ns, with prior selector010/powergood1 cases. No manual clock period override.
Powergood Q case alone was insufficient in elaborated model; steady model agrees
with XCI125MHz, not physical/startup/calibration/CDC qualification. Two optional
report commands unsupported at RTL stage; failures retained. Next safe offline
step: vendor RXRATE mux cone/runtime constraint review. NoHW; maintenancehold.
Evidence genesys-master-integration-2026-11-08/rxrate-runtime-direct/report.json.

2026-11-08 RXclockaudit confirmsactualprimitiveRXOUT_DIV2/TXOUT_DIV2/data20,
modelC_RX_OUTCLK125MHz/BUFGdiv1/USRCLK125. RXOUTCLKSEL010/RXSYSCLKSEL00,
RXRATEdriver vendorpowergoodmux (startup001/runtimeUSER000). GeneratedXDC
powergooddonecase1 applieddiagnostically toexactoneQ plus6selectors:RXstill4ns,
TX8ns. StartupoverridehypothesisINSUFFICIENT, nothardwarefrequency/defectproof.
OfficialUG903/UG576context recorded, no7seriesguidance adopted. NextsafeRXRATE
propagation/directruntimepinmodel audit, no hardwaredivider/manual8nsoverride.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/rx-clock-runtime/report.json.

2026-11-08 clockreview TXruntime model reconciled, RXqualification REFUSED.
XCIinternalTX/RXUSRCLK125MHz/helperratio1. VendorXDC selectsTX/RX010 duringknown
runtime; TXcalibration overrides101. OurRTLonlyelab omittedIPXDC. Diagnostic
exact6bitruntimecases(nofullXDC/waiver/falsepath/manualclockoverride) changes
TXOUTCLK6.4→8ns; RXstill4ns. PrimitiveCPLL4/4/refdiv1/data20 receipt, someproperty
aliases/driverqueries incomplete—notfullnetdriverproof. NextsafeRXrecoveredclock
model/divideraudit/vendorvalidation; calibrationtimeline/physical proof pending.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/gt-runtime-clock-review/report.json.

2026-11-08 clockqualification REFUSED derivedperiodmismatch. ActualcopiedXCI
ref156.25MHz vsfreerun125, line2.5/raw20; prior125referenceassumption rejected,
strictprofilechecker/fourmutants refuse. DellRTLclockquery rootPS8ns/ref6.4ns,
actualhelperbuffers autoTXOUTCLK6.4ns/RXOUTCLK4ns vsnativeexpected8ns. TX/RX
OUTCLKsourcePMA, calibrationselection/dividers requireactualparameterreview.
No manual8nsoverride/falsepath/resetexception; elaboratedtimingmodel notphysical
frequency orhardwarebug proof. Nextsafe GTselectors/CPLLcalibration/ratioaudit
beforeconstraints/admission. NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/clock-preflight/report.json.

2026-11-08 combinedphysicalRTL V2elaborationDellPASS,localTTL0/1 exported.
ExactV1→V2stringtransform onlyportexposure/aliases;6initfilesequal/no statelogic
change. Resetvectortrim5→4warningGONE;0errors/critical/unresolved.211warninglines
remaining=9unusedoutputconnection,1vendorCPLLpriority,100unusedseq,100userdata,
1emptyblackboxquery. No vendorprioritywaiver orphysicalproof. NoGPIOpinmapping/
PShardprimitive/logicsynthesis/timingCDCclosure. Nextsafe explicitclock/CDC
constraintcandidate/netlistvalidation beforefullsynthesis. NoHW/lease/program;
maintenancehold. Evidence genesys-master-integration-2026-11-08/
physical-rtl-elab-v2/report.json andoutputonlydiff.

2026-11-08 combinedmaster/GTH/dualHPM-adapter RTL/IP elaboration completeDell
sharedslot/synth_design-rtl (NOTlogicsynthesis),0errors/critical/no unresolved
modules. RTL+6initfiles reproducebyteexact aftergeneratoroutputdirfix; vendorIP
sourcesprivatecopied/pinned.212warninglines:unconnectedoutputs9,vendorpriority1,
unusedsequential100,userdata100,resetvectortrim1,no-blackbox-query1. Resetvector
5→4/localoutputsnotexported requireconsumerreview beforeadmission; no blanket
warningwaiver. PShardprimitiveexternal/noXDC/physicalCDC/timing/boardproof.
Nextsafe resettrim/localIOobservation+vendorreview thenrepeat scopedelaboration.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/physical-rtl-elab/report.json.

2026-11-08 isolatedMasterGTHAdapter PASS3tests0.711s. Existingraw20drtio_gth/
userclk1.7.22 pattern, independentmanagement125MHz freerun/DRP,externalmode/
PRBS0/loopback0; RXalignerdedicatedreset request|!rxpma|!rxdone|!rxactive.
Fabric testoffset0→readinessloss/clear→freshoffset3 reacquire; nonraw20refuse.
DynamicphysicalInstancesREMOVED/functionalreset/idealRX, NOTGTprimitive/relock/
clockwatchdog/deterministiclatencyproof. No platformpins/IP/constraints installed.
Nextsafe PS/master/GTHassembly+VerilogIPbindingvalidationDell/explicitclocks.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/gth-adapter.json.

2026-11-08 nativeencodedlinkboundary down/reopen/AUX PASS7.031s. Native
master+satelliteUP/exact2wordAUX, masteradmitoff/resetrequest/statusoff→DOWN,
statusrestore/requestoff/admitoff holdsDOWN64cycles, admiton→UP/exactsecond2word
AUXslot1/error0/masterprotocol0. FixtureexplicitresetcapableSYS correction.
Ideal8ns/raw20wires/clocksalwayslive, no GTwizardreset/clockstop/physicallock or
AUXpointerreset claim. Nextsafe actualGTreset/status/clockinterface review and
isolatedphysicalplatformadapter. NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/native-link-relock.json.

2026-11-08 masterlinkboundary+integrationelaboration PASS2tests0.249s.
GTresetrequest=coordinatorreset NOT~admit (clocksrestartbeforeadmission); permit/
request/resetdone/clockactive/aligned singlebitMultiRegintoSYS, codec rx_ready
inhibitedwithoutconditions/statusloss/reset. Optionalassemblybinds samecodec
and exposesGTresetrequest; elaboratedwithactualPSadapter. clockactiveexternal
qualifiedinput/no watchdog; GTwizardresetnotconnected/nopeer/physicalproof.
Nextsafe nativeencodedlinkboundaryreset/relock thenGTreset/statusownership.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-integration-2026-11-08/link-boundary.json.

2026-11-08 newmasterintegration actualPS-pinadapterbehavior PASS2tests9.827s.
ExternalAXIhost drives export-namedPSsignals notinternalbus. HPM1managementID/
handshake/HPM0profile/length12/resetclosedAWARready0/HPM1stillaccessible/reopen
length0/new68exact. PSsource8ns/TXSYSRIO14/RX18 idealnamedclocksconsistentwith
sourceclockconnections; notphysicalclockpropagation. PSsignaladapter nothardPS,
codecnopeer/nopackettraffic. Nextsafe synchronizedlinkadmission/transceiverreset
boundary thenphysicalPS/GTHplatformcandidate/synthCDC. NoHW/lease/program;
maintenancehold. Evidence genesys-master-integration-2026-11-08/ps-adapter-behavior.json.

2026-11-07 isolatedGenesysMasterIntegration elaborationPASS+3pinchecks,
4tests0.257s. NativeTSCfine3/KInow64/master/localRTIO/routing/GrayAUX/mapCDC/
dualingressreset assembled. PSmanagement/control/ingressclocks=PSplclk0,
nativeSYS/rio/rio_phy=callerTX,RX=callerRX, HPM0/1clocks=plclk0; allsyncdomains
exist/resetcapable. Actualexportadapterpinvalidation forbothHPM. No PSprimitive/
GTHwizard/constraints inassembly, no packetadmission/transceiverreset hookup,
no behavioralnewassembly/synth/physicalproof. Nextsafe actualPSadapterbehavior
thenphysicalplatform+packetresetcandidate. NoHW/lease/program; maintenancehold.
Evidence genesys-master-aux-gray-link-2026-11-07/integration-elaboration.json.

2026-11-07 resetAPI DellCortexA53object compilePASS slot1/3 ARM13.2.1,
O2/freestanding/WallWextraWerror. ELF64AArch64RELentry0/noUND/callbackBLR inspected,
4sourcepins+fetchedobjectSHA match. Compileonly/noentry/linkedfirmware/directMMIO/
agentcore/OCM/realbusfaultproof. ExistingCPUownership/runtime unchanged.
Nextsafe isolatedintegrateddualHPMPS/master/AUXtopelaboration withclock/reset
ownership; agentexecutioncontext/physicalCDC/restoration remainHWgates.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/reset-driver/a53/report.json.

2026-11-07 recoverycontextreview/portablemanagementdriver PASS20hostcases
ASAN/UBSAN. CPU0foregroundnetwork/debug andCPU1CoreDMA preserved; CPU2/3not
assigned/qualified. PortableAPI identity/boundedpoll/noautomaticretry/attemptflags,
allcallbackfailstages includingeffectbeforeerror,timeout/reservedbits/explicit
abandonment PASS. Pollcount notcallbackhangbound; noagentELF/core/OCM/realMMIO
faultproof. ExistingA53schedulerbinding unchanged/excludesB000managementrange.
Nextsafe DellA53compile andisolateddualHPMtop; recoverycontextremainsHWgate.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/reset-driver/report.json.

2026-11-07 dualindependentfullAXIingress resetmodelPASS8.134s. HPM0style
write68committed/native17/Bunaccepted, HPM1styleMMIOB0000000reset/status/identity
remainreachable;5domainready/admissionreopen,no staleB,length0/new12correct.
Two behavioralinitiators NOTsameA53blockedMMIOrecovery proof. SeparateHPMport
alone doesnotensure blockedcore canexecute manager; autonomousrequester/core
ownership architecture required. Moduleexposesreset_out/targetgate; parentmust
wiretargetresets/packetadmission. NotphysicalPS/synth/CDC/boardproof. Nextsafe
recoveryagent/clockownership review andisolateddualHPMtop integration.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/dual-ingress.json.

2026-11-07 DellisolateddualHPMwrapper V2 BDvalidation/HDLexport PASS.
V1 generated but2criticalunassignedHPMsegments retained/notadopted. V2explicit
HPM0A0000000/128KiB/HPM1B0000000/4KiB,125MHzinputdeclarations, validateBD+
generatewrapper marker/noERROR/WARNING/CRITICAL. Actualscalarpins testedstrict
HPM1helper incldirections/widths,3testsPASS0.042s. Notphysicalclock/synth/route/
fullmastertop/boardproof. Nextsafe dualingressintegration/simmanagementwrite
whiletargetBmissing before synthesis. No deployedPS/HW/lease/program changes;
maintenancehold. Evidence genesys-master-aux-gray-link-2026-11-07/
ps-hpm-wrapper-v2/report.json; V1preservedinps-hpm-wrapper.

2026-11-07 DellPSdualHPMquery PASS underbuildslot, no synthesis/HW.
ActualIPGP0/1width32/address40/ID16, bothHPMclockinputs found. Connectedprobe
addressassign HPM0A0000000/HPM1B0000000, managementBASE correctedB0000000
(previousA0020000superseded); MMIOregressionPASS0.086s. Rawquery/export/log
fetched/SHA. BDexplicitlyUNVALIDATEDwarning, interfacefrequency100MHzmetadata
notfinalclockqualification; scalarHDLexport/helperpending. NoPSdeployedconfig
change. Nextsafe validateddualHPMwrapper/export onDell thenclock/resetmapping.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/ps-hpm-query/report.json.

2026-11-07 independentmanagementHPM sourcecandidate prepared. CurrentlocalRTIO
PSproperties GP0=1 GP1/2=0,GP0width32; diagconnectsHPM0. Separateoverlay enables
GP1width32 whilepreservingGP0; strictcandidateHPM1pinhelper validatesdirection/
width/allpinsbeforewiring. Two syntheticfixturetestsPASS0.030s/fourrefusals,
NOTactualPSexport proof. HPM1addresssegment unknown; management0xa0020000 is
PROVISIONAL/notassumedreachable. No installedPSproperties/helper/IP/bitstream
changes. Nextsafe DellisolatedPSIPquery actualHPM1pins/addressrouting. NoHW/
lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/dual-hpm-candidate.json.

2026-11-07 stocksharedAXIdecoder managementadoption REFUSED. Characterization
PASS0.029s reproduces missingtargetB retainswriteselection andblocksmanagement
AW despite managementready1; independentmanagementARworks; targetB releaseslock.
Alwaysliveregister slave alone insufficient. Fixtureedge scheduling corrected
foroneAW anddecodepropagation. Actualdiag_gateware uses connect_ps_hpm0; second
managementingress notconfigured/qualified. Nextsafe inspectPSHPM/independent
managementport, or explicitabortownershipprotocol—no silentcounterclear/fakeOK.
NoRTLadoption/HW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/parent-decoder-refusal.json.

2026-11-07 separatelivemanagementMMIO PASS1test0.083s. AXILite0xa0020000
identity/command/status, commandfull32bit0..3only,2resetepisodeswithtargetreset
andmanagementaccessible,3badreads/5badwritesSLVERR/commandunchanged. FixtureAW/W
mustpresenttogetherforpinnedbridge; initialsequentialAWtimeoutcorrecteddriver.
Softwareordered/boundedprotocol+unknownoutcome/noretry documented. Statusbits
independent/notatomic; alignedonly/notrealparentAXIdecode/managementresetproof.
Nextsafe fullAXIparentdecode bypassingtargetgate/reset. NoHW/lease/program;
maintenancehold. Evidence genesys-master-aux-gray-link-2026-11-07/management-mmio.json.

2026-11-07 synchronizedcommand/fullpath reset PASS130.371s. Livemanagement
8ns/control10/PS8/master14:actualAXIlengthwrite68committed/native17, Bvalidnot
accepted; handshake/reset/reopen no staleB orobservedreplay, length0/new12correct.
Thenactive64wordAUXabort and3fresh1/3/17wordrequestreplypairs exact/error0/empty.
CSRreset0 NOTrollbackevidence forexternaleffects; softwareunknownoutcome/no retry
retained. TestbenchAXIdriver managementsamephaseasPS, no livemanagementMMIObank.
Clockslive/notphysicalGray/reset/retention/boardproof. Nextsafe livemanagement
MMIOplacement/softwarecontract andphysicalconstraints beforeHWadmission.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/command-full-path.json.

2026-11-07 synchronizedmanagement/resetcontrol handshake PASS5resettests
0.051s. Addedexplicitabandonment_ready afterlowseen; request/abandoned levels
MultiRegtocontrol, resetstatus/ready/admit MultiRegback. Twoepisodes stalhigh
refused thenfreshhandshake/perdomainready complete. Always-live management and
control required, notresettablePLAXIbank/softwareMMIO implementation; noasync
managementreset/physicalCDC proof. UnknownAXIoutcome/noautoretry unchanged.
Nextsafe fullpathcommandbridge integration thenunacceptedAXIcompletionreset.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/reset-command-handshake.json.

2026-11-07 sequencedfullpath activeAUXreset PASS125.554s +2AXIgate tests
0.014s. Independentcontrol10ns,PS8/master14;releaseoutputs5targetdomains,
readyacks→admitMultiRegPS→5channelAXIgate. Startup/active64wordabort withfresh
abandonment/allready,3freshpairs exact/error0/finalempty PASS. Constructorwidth
refusal addedwhilefullpathrunning (datapathunchanged), checkedseparatelywithgate
behavior afterward. Testbenchcontrolinputs/notrealPS-controlCDC, AXItriggerB
alreadyaccepted/nooutstandingresetclaim, clockslive/noHWphysicalreset/Graybounds.
Nextsafe synchronizedPS-controlrequest/abandonment thenoutstandingAXI outcome.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/sequenced-full-path.json.

2026-11-07 per-domain resetreleaseacks+control PASS4modeltests0.027s.
Privateclock-following releasedomains/AsyncResetSynchronizer/localcounter/ready
MultiRegtolivecontrol. ActualB/privateBedges suppressed AFTERreadyclear; Aready
only blocksadmit, resumeBopens. Secondresetreadyclear/staleabandonmentrefused/
freshhandshakeopens. Functionalresetoverride, reset_out notwholetargetdistributed.
Notasyncstoppedclear/physicalreset/timing/watchdogproof; alreadyready clockloss
notdetected. Nextsafe reset_out/admissionfullisolatedpathintegration withseparate
livecontrol/targetownership. NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/reset-domain-acks.json.

2026-11-07 AuxResetControl candidatePASS2tests0.004s. Control-domainFSM
holdsreset until readyvector0 andfreshPSabandonment low/high afterrequestclear,
thenwaitsallready beforeadmit. Stalehighready/abandonment refuse, missingdomain
blocks, newepisode requiresnewhandshake; ready loss inhibitsadmit. Inputs assumed
synchronized/requestspanscontroledge. No per-domain resetdistribution/acks or
clockstopwatchdog; readyloss notautoreset. Abandonment NOTrollback/noautoretry.
Nextsafe per-domainreleaseacks/synchronizedhandshake/fullpathintegration.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/reset-control.json.

2026-11-07 fullmodeledpath activeAUXreset PASS104.105s. Active64wordTXframe
asserted then all5domainsPS/SYS/RX/rio/rio_phy reset40PScycles, clockslive.
TriggerAXIB alreadyaccepted (no outstandingAXIresetclaim). TXbusy/length0,
master/peerRXnotpresent/peerresponses0 forabortedframe; then3fresh1/3/17word
requestreplypairs exactoverAXI/CDC/nativelink,error0/finalempty/overlap.
Functionalreset only, notphysicalsequencer/stoppedclock/retention proof.
Nextsafe explicitresetadmission/sequencer/unknownAXIcommit review; physicalGray
bounds/restoration remain gates. NoHW/lease/program; maintenancehold.
Evidence genesys-master-aux-gray-link-2026-11-07/full-path-active-reset.json.

2026-11-07 GrayRX partialframeabort PASS1test3subcases0.750s:1/7/255words
withoutEOP, no publication, coordinatedSYS+RXreset/inputdisabled; retainedSRAM
stillpresent butnotpublished, fresh2wordpacket exact/newwrite1/read0/error0.
Fixtureextraedge drains registeredfinalnibble beforepause (initial1word check
otherwisehadnocommittedword). Explicitreset_lessMemoryToArray testmodel.
RXonly, notcontroller/TX/nativelink/PSAXI reset; clocksrunning/resetphysical
unqualified, oldtail notresumed. Nextsafe all-domainownership/fullpathinterrupted
TXRX/AXI resettest. NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/active-rx-reset.json.

2026-11-07 fullPSAXI/CDC/nativeAUX requestreply modelPASS60.693s.
3requests+3replies sizes1/3/17=42wordsexact, PS8ns/master14ns;PSAXITXSRAM/
length/trigger→nativeencodedlink→peerWBreceive/reply→PSRXCSR/SRAM/consume.
RXerror0/finalempty, actualAXIaccess/nativeAUXframeoverlap observed. Sequential
requests notsaturation. Raw20model notphysicalGTH/boards/firmwareCRC/discovery.
Nextsafe alldomainresetcontract and abortactivemultiword/reset/freshrecovery,
retainingAXIunknowncommit semantics. NoHW/leases/program; maintenancehold.
Evidence genesys-master-aux-gray-link-2026-11-07/full-axi-link.json.

2026-11-07 expandedmastermap PSCDC integrated crossedtestPASS20.395s.
Optionalps_clock preservesdefault; fullAXIconverter onPS, maintained5channel
commonresetcrossing to masterSYS. PS8ns/master14ns:profile/AUXCSR/TXSRAM,
7lengthvalues/nativewords,5invalidreadSLVERR/ID/recovery PASS. IdlePS+SYSreset
thenidentity/length0/new12 PASS. FixtureexplicitresetcapableSYS needed; implicit
simSYSresetless refusedelaboration. Functionalreset only, idlecontrolreset NOT
wholeRX/link active reset orretentionproof. Nextsafe simultaneousPSAXI+native
packettraffic thenall-domainactive resetcontract. NoHW/leases/program;
maintenancehold. Evidence genesys-master-aux-gray-link-2026-11-07/
crossed-master-map.json.

2026-11-07 masterAUXalignedlengthCSR corrected/testPASS7.471s. Beforefix
actualAXI write4/read512 FAIL3.438s. Guarded finalizedMiSoClengthreadback
storage_full&~3 (existingAuxPSpattern), notupstreamedit. Sevenlengths0/4/12/68/
256/1020/1024 exactbyte readback/nativeTXstorage=bytes/4/noTXtrigger. Existing
SRAM/profile/5SLVERRcases/recovery retained. Alignedonly/notzerolengthTXproof.
Nextsafe insertPS/masterCDC inexpandedmap/independentclocks/coordinatedreset.
NoHW/leases/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/length-csr.json.

2026-11-07 optionalmasterAUXmap PASS expandedtest3.985s +defaultmap error
regression4.238s. Bank4 AUXCSR0xa0002000, SRAM0xa0010000/16KiB viaexisting
boundedrouter. FullAXITX2words exact/profileunchanged;5hole/below/above/highalias
readsSLVERR/ID/recoveryPASS. Originalmap remainsdefault/noAUX, partialCSRrefusal
retained; optionalSRAM nativebyteenables/aliases retained. Samecontroldomain,
PSCDCnotinserted; nativealignedlengthreadback unresolved. Nextsafe lengthCSR
correction thenexpandedmapCDC. NoHW/leases/program; maintenancehold. Evidence
 genesys-master-aux-gray-link-2026-11-07/master-map.json.

2026-11-07 same-native-link GrayAUX PASS4modeltests112.974s. Explicit
controller_type injection preserves upstreamdefault; candidatebothendpoints.
9packets/direction1/3/17words exact/wrap;64wordrequest/reply concurrentactualRT
frame overlap and20cycle remotepulse;RXphase2/duplicateowner/domainrefusals PASS.
Raw20encoded simulation notphysicalGTH/twoboards/resettraffic/CRC/discoveryproof.
Nextsafe GrayAUXCSR/SRAM isolatedmastermap/PSclockcrossing withbounds; active
reset/physicalGrayconstraints unresolved. NoHW/leases/program; maintenancehold.
Evidence genesys-master-aux-gray-link-2026-11-07/report.json.

2026-11-07 isolatedGrayAuxController Wishbone/CSR testPASS1.318s.
NativeTXengine/layout retained, GrayboundedRX substituted; DW32only enforced.
FiveCSRnames/order preserved,12packets1/3/17words exact viaactualWishboneRX
8192bytewindow,ringwrap,RX8ns/SYS22nsphase3. RXwrite attemptsignored/wordretained;
TXSRAMwrite/read persists. CSRmethodtest notfinalizedPSbank/addressmap; nativeTX
engine nottransmitted here, onepacketoutstanding pacing/noactive reset proof.
Nextsafe same-nativelink TX/RX/coexistence controller test beforePSmapping.
No installedsource/HW/lease/program; maintenancehold. Evidence
 genesys-master-aux-pointer-review-2026-11-07/gray-controller.json.

2026-11-07 GrayboundedRX concurrentRX/CSRconsumer PASS suite15tests6.932s.
24packets/168words sizes1/3/17 exactordered,3ringwraps, RX8ns/SYS22nsphase3,
RXactive whilepriorpacketread overlap observed; finalempty/readpointer0/error0.
NativeCSRstrobes/directactualMemoryport, notPSAXI. Testpacingmax3outstanding,
notunequalclock saturation/drop orresetduringmultiword proof. PhysicalCDC
bounds/resetrelease stillpending. Nextsafe nativecompatible isolatedAUXcontroller
WishboneSRAM/CSRmap integration thenactivetrafficreset. NoHW/lease/program,
maintenancehold. Evidence genesys-master-aux-pointer-review-2026-11-07/
gray-concurrent.json.

2026-11-07 isolated GrayboundedRX integrated PASS14comparisontests6.327s.
Separate derivedReceiver uses registeredGraypositions bothdirections, localbinary
memory/full/empty; lengthlimit/discard/modulofull fixes retained. Grayvariants
boundary1020/1024accept/1028/2048reject+recovery/fullringpreserve/reuse/drain PASS.
UnequalRX8ns/SYS22nsphase3 seven2wordpackets published/exact14words/remotewrite7.
Unequalcase no concurrentconsume; physicalGraybounds/resetrelease unqualified.
No nativeinstallation/controller/boardimage changes. Nextsafe independentclock
producer/CSRconsumer thenisolatedcontroller/reset integration. NoHW/leases/program;
maintenancehold. Evidence genesys-master-aux-pointer-review-2026-11-07/
gray-receiver.json.

2026-11-07 boundedRX fullring test initiallyFAIL(error0vs1): widened Migen
write_pointer+1 comparison does not wrap7to0. Isolatedcandidate now explicit3bit
next_write_pointer beforefullcheck. Suite8testsPASS3.493s:7published3wordpackets,
normal8th/oversized257word drops/error, all21publishedwords preserved, consume1
thenfresh2word slot7, remainingexact/readpointerwrap0empty. Priorlengthtests and
nativeoversizebug reproduction retained. Equalidealclocks, binarypointerCDC
unqualified. Nextsafe registeredGrayoverlay/independentclock regressions.
No installedsource/HW/lease/program changes; maintenancehold. Evidence
 genesys-master-aux-pointer-review-2026-11-07/bounded-full-ring.json.

2026-11-07 isolated boundedReceiver lengthfix PASS7comparisontests2.953s.
Derived pinnednativeRX, FRAME limits words256 beforewrite/EOPpriority; DISCARD
consumes throughEOP withoutpublication.1020/1024 accepted;1028/2048error/rejected,
slot0not overwritten, nextshortvalid exact/readpointer0 afterreject. Unchanged
native1028bug reproduced separately. No installedsource changes. Binarypointer
CDC unresolved; candidatefullring/concurrentconsume tests nextbeforeGrayoverlay.
NoHW/lease/program; maintenancehold. Evidence
 genesys-master-aux-pointer-review-2026-11-07/bounded-receiver.json.

2026-11-07 nativeAUX oversize rejection FAIL dynamically reproduced. Three
characterization tests complete1.178s:1020/1024bytes published exactcheckedwords,
error0;1028bytes INCORRECTLY published error0 and word256 overwrites slotword0.
Afterack shortvalidpacket exact in nextslot for allcases. Unchanged actualReceiver
raw4bitnibbles and realMemoryreadport, ideal8nsclocks isolate lengthsemantics.
TestsPASS means bug reproduced, NOT receiverqualification. No physicalfault or
normalTXvalidationbypassclaim. Nextsafe isolatedcorrectedRX wordlimit with
explicit discardthroughEOP/precedence thenboundary/recovery/fullring tests.
No upstream/HW/lease/program changes, maintenancehold retained. Evidence
 genesys-master-aux-pointer-review-2026-11-07/native-packet-bounds.json.

2026-11-07 nativeAUX packet publication/bounds staticreview: DW32 RX counter
counts converterwords, width9/max511 yet compares frame_counter==max_packet1024
(bytes): unreachable guard. Payload low8counterbits address256wordslot, word256
aliasesoffset0 in current uncommittedslot. ASTpins actualexpressions/sourceSHA.
SIGNAL_FRAME publishes after SRAMwrites; fullring withholds pointeradvance,
so currentfree-slot writes are not automatically published. EOP NextState follows
length-error NextState in FRAME; overlay must define rejection precedence.
Staticanalysis only, no malformedframe execution or normalfirmware abuseclaim.
Nextsafe native1020/1024/1028byte/EOPoverflow/recovery tests beforeoverlay.
No upstream/HW/lease/program changes; maintenancehold retained. Evidence
 genesys-master-aux-pointer-review-2026-11-07/packet-bounds.json.

2026-11-07 ring reset stop/restart matrix PASS suite7tests0.194s. Fourreset
cases: SYSstopped, RXstopped, bothstopped SYSfirst and RXfirst restart. Independent
control domain keeps test running; actual scheduled edges suppressed/counted
perdomain. Reset helduntilbothdomainsrestart. Retained staleSRAMnotpublished;
freshwordexact/consumedonce/finalpointers1 each. No earlyrelease/onesidedreset
proof, no physical asyncreset/metastability/timing/BRAM qualification.
Nextsafe nativeAUXmultiwordpublication/overflow semantics overlay review.
NoHW/leases/program; maintenancehold retained. Evidence
 genesys-master-aux-pointer-review-2026-11-07/ring-reset-matrix.json.

2026-11-07 ring queued-data/stopped-reader reset model PASS suite6tests0.138s.
Two wordsqueued before actualSYS schedulededges suppressed. Bothresets asserted
stopped, heldthroughrestart; staleSRAMretained but present0, freshslot0wordexact
thenconsumedonce. Important modelcorrection: stockMigenMemoryToArray generates
resettable storage; testlocal lowering marks SRAMwords reset_less before reset
insertion. No sharedsimulator/sourceRTL change, no hardwareerasureclaim.
Notphysicalasyncreset/BRAM/nativeAUXpacket qualification. Nextsafe writerclockstop/
bidirectionalrestart resetcases. NoHW/leases/program; maintenancehold retained.
Evidence genesys-master-aux-pointer-review-2026-11-07/ring-reset.json.

2026-11-07 dualclock SRAM ring ownership harness PASS plus4pointertests,
5total0.119s. Actual Migen Memory separate RXwrite/SYSread ports, registered
Gray pointers both directions, oneempty slot (7usableof8). Four fill/reject/drain
batches deliver28exactorderedwords acrosswraps;4fullwrite attempts5RXcycles each
blocked/no0xdeadbeef, freedslots reusable. One32bitword/slot only, readwait3edges;
not nativeAUXpacketmemory/throughput/physicalBRAMCDC proof. Nextsafe queuedmemory
reset/stoppedclock tests. NoHW/lease/program, maintenancehold retained. Evidence
 genesys-master-aux-pointer-review-2026-11-07/ring-memory.json.

2026-11-07 isolatedGraypointer rapid/negative extension PASS4tests0.044s.
100increments source8ns/destination22ns phase3 width8: remote skips samples,
nondecreasing exactfinal100. Negative3bit case8unconsumed advances returns0,
aliasing empty: Grayalone notFIFO/full detection. Documented mandatory bounded
occupancy before completeunconsumedlap; nativeAUX oneemptyslot policy or proven
wrapbit scheme required. No SRAM/nativeAUX integration/physicalCDC proof.
Nextsafe boundedringownership harness withactualdualclockSRAM publication tests.
NoHW/lease/program; maintenancehold retained. Evidence
 genesys-master-aux-pointer-review-2026-11-07/rapid-pointer.json.

2026-11-07 isolated AUX Gray pointer candidate PASS2modeltests0.024s.
Own binary pointer advances at most1/sourceedge; binary and Gray registered
same edge, MultiReg Gray only then combinational decode.24increments/3wraps,
onebit transition each, settled remoteexact PS8ns/RX14ns; coordinated reset
fromnonzero clears both sides. Invalidwidth/domain declarations refuse.
Not connected to native AUX. Settled test not rapidproducer/SRAMvisibility/
fullring/clockstop reset proof. Physical Gray skew/maxdelay/resetrelease gates
remain. Nextsafe rapidprogression/ring-memory ownership tests offline.
NoHW/leases/program; evidence genesys-master-aux-pointer-review-2026-11-07/
gray-candidate.json; maintenancehold retained.

2026-11-07 native AUX RX pointer source/bit-skew review complete, NOT QUALIFIED.
Pinned actual Receiver AST confirms direct read_pointer->read_pointer_rx and
write_pointer->write_pointer_sys MultiReg. Exhaustive eight 3bit increments:
3->4 permits six nonendpoint bitwise combinations; mixed0 can falsely compare
empty with consumer0 while both stable producer endpoints differ. Conservative
possibility only, no physical failure/probability claim. Gray reference changes
one bit per increment inclwrap but is NOT a complete fix: registered encoding,
decoding/timing bounds/reset and packetSRAM visibility/full-ring proof required.
PS bridge reset does not imply native AUX reset. Required coordinated master/
rtio_rx reset with admission disabled, pointers/pipelines cleared before traffic,
stopped recovered-clock release qualification remains. Script/report reproduces.
Nextsafe isolated Gray-pointer overlay design/tests; no upstream/HW changes.
Evidence genesys-master-aux-pointer-review-2026-11-07/report.json.

2026-11-07 PS/master CDC committed-write/lost-response model PASS, suite5tests
1.154s. Target records side effect before PS accepts B. Coordinated reset drops
unaccepted B, preserves modeled external effect, no staleAW/W/B or duplicate
commit over30PS cycles; fresh distinct write completes B, exact2effects total.
Requester cannot infer rollback: prior unacknowledged write stays unknown and
must not auto-retry. Persistent target effect is explicit Python model, not HW.
Functional reset override only; coordinated requester/target reset assumed.
Nextsafe reset ownership/native AUX binary RXpointer CDC review before target
integration. NoHW/lease/programming, maintenancehold retained. Evidence
 genesys-master-cdc-review-2026-11-07/committed-write.json.

2026-11-07 PS/master CDC stopped-edge queued-write model PASS; suite4tests
0.985s. Test-local simulator tick filter suppresses actual master/private FIFO
rising/falling events (counts assert zero delivered/positive suppressed), without
editing shared simulator. Queued AW/W accepted, no target request or fabricated
B while stopped. Both resets asserted stopped and held through restart; no stale
request after release, fresh address/data delivered exactly. Functional reset
special only: physical asynchronous reset/release timing NOT qualified. Fresh
request delivery does not claim complete write response. Nextsafe alreadycommitted
write/lostresponse/reset case, preserve unknown outcome/no retry. Native AUX RX
pointer CDC separate gate. NoHW/leases/programming, maintenancehold retained.
Evidence genesys-master-cdc-review-2026-11-07/stopped-clock.json.

2026-11-07 PS/master CDC unequal-clock transport model PASS. Three tests
(2 construction+1 transport) in0.839s. Six writes/six reads, PS8ns/master14ns,
independent AW/W delays, seven-cycle ready-low at every receiver, byte-exact
40bit addresses/32bit data/strb and response codes0/1/2 preserved. Test driver
handshake corrected to avoid holding valid for an extra accepted cycle.
Functional reset special override only; reset not asserted in this transport
case. Actual stopped-clock/reset/stale replay remains pending, no physical CDC
qualification. Evidence genesys-master-cdc-review-2026-11-07/transport.json.
Nextsafe actual stopped-edge/commonreset tests offline. NoHW/lease/programming.

2026-11-07 PS/master AXI-Lite CDC candidate implemented in master_ps_cdc.py.
Five maintained LiteX stream CDC FIFOs depth4 explicitly request common reset;
response directions reversed. Constructor rejects equal declared clocks, non32bit
data, address truncation and non-rw interfaces. Two construction tests PASS
(0.070s), verifying two reset synchronizers/private domains per channel and four
invalid configurations refused. These are NOT dynamic CDC/reset/clock-stop tests.
Caller must coordinate requester, both external domain resets and target reset,
abandon outstanding transactions before release; committed writes cannot roll
back and unacknowledged outcomes stay unknown. No automatic timeout/retry.
Nextsafe dynamic unequal-clock/backpressure/actual stopped-edge/reset tests.
No HW/lease/reset/programming; existing maintenance hold preserved.

2026-11-07 PS/master CDC source-contract review complete, implementation pending.
Pinned LiteX AXILiteClockDomainCrossing creates five independent channel FIFOs;
all omit with_common_rst, whose stream default is False. Stock wrapper alone
is not accepted as a qualified reset boundary. Reproducer review_ps_cdc.py
checks actual AST/default/calls and records SHA256 source pins. Dynamic reset,
clock-stop and stale-commit tests NOT_RUN. Migen schedules domain edges; merely
gating a combinational clock signal or lowering ready is not clock-stop proof.
Next implement coordinated bridge/target reset and test actual stopped edges,
including unknown write outcome after commit; no automatic retry. Native AUX
binary RX-pointer CDC remains a separate gate. No HW/leases/reset/programming.
Evidence evidence/genesys-master-cdc-review-2026-11-07/report.json.

2026-11-07 reversed roles same-link AUX candidate PASS4modeltests (3main111.144s
+phase5.875s). Actual upstream AUXcontroller attached to existing native master
link (no duplicateLinkLayer), satellite nativeAUX peer.9packets/direction sizes
1/3/17words exact/ringwrap;64word request/reply coexistswithRTframe overlap and
remote20cyclepulse; duplicateowner/declaredPSvsTXclockmismatch refuse;RXphase2
casePASS. Correct nativeAUX width4bits vsRT16/raw20; no CRC/firmware claim.
Clocksource review: existingSYS=PSpl_clk0 !=GTHTX phase; nativeTSC/CRI/controller/
TX requiremaster ownership, separatePS transactionCDC needed. RXnative SRAM
port rtio_rx, binaryringpointers MultiReg/errorPulseSynchronizer observed—not
atomicCDCqualification fromsimulation. Explicit future reset/stalecommit gates.
Evidence evidence/genesys-master-aux-offline-2026-11-07/{report,clock-contract}.json.
NoHW/leases/reset/build/firmware/oldimages change. Nextsafe PS/master transaction
CDC model/reset/clock-stop tests; retain separateRXpointerreview beforeHW.
PhysicaldirectKasliSFP0 cable answerpending; maintenancehold notbypassed.

2026-11-07 reversed roles A53 API stage PASS: exact CSR-map generator/header,
profileGSM1/fine3/125MHz checks, explicitCRIowner0/remoteRX guards beforewrites;
target→fence→now64hi/lo→fence→lowodata commit→boundedstatus. HostC model27cases
ASAN/UBSAN PASS incl13failurestages/noautomaticretry and commit-unknown flag;
2generator tests/13mapmutants reject, headerreproduces. ExistingDell ARM13.2
freestandingA53 object buildPASS via slot2/3, noUND/DSB inspected, actual3source
hashes/object fetchedandmatch; no ELFentry/linkedfirmware/boardexecution.
Modelcallbacks errors do not prove realbusfault recovery; readsnapshot checks
not locks, OK=submitted notphysicaledge. No newHW/lease/reset/clock/program.
Evidence evidence/genesys-master-api-offline-2026-11-07/report.json; remoteunique
job genesys-master-api-20261107-v1 complete, no retry. Nextsafe review PS/GT clock/
CSRownership andsingle-native-link AUXattachment before target/firmware integration.
PhysicaldirectSFP0 cableanswer stillpending; existingmaintenancehold notbypassed.

2026-11-07 reversed roles PSbus stage PASS: separate GenesysMasterCSR AXI32/
addr40/id16→nativeMiSoC banks (now64kernel/profile/master/routing), checkedSLVERR.
4uniqueCSR cases+4routing regressions PASS; three runs3+2+4 executions inclnew
read-error/nonzero64bit cases. ProfileGSM1/fine3/125MHz, big-wordnow64 readback,
AXIserializedTSCload/remotecredits and4isolatededges40cyclewidth PASS. Below/above/
highaddressalias R/W andpartialwrite refuseSLVERR, responsebackpressure/ID/recovery
PASS, targetunchanged. OldLocalRTIO sourcehash unchanged. Pairfixture gained
optionalnow64 only/defaultoldmode; regressionPASS. MapactualfinalizedCSR widths/
order saved evidence/genesys-master-csr-offline-2026-11-07/csr-map.json. NoGT/CDC/
AUXmasterfirmware/DMAkernelABI/boardimage credit, alignedsinglebeat only, noHW/
lease/reset/build/program. Nextsafe map-generatedA53 API/profile/timeunit checks,
hostMMIOmodel tests and Dellcrossbuild before hardware integration.

2026-11-07 reversed roles routing stage PASS,4bounded Python RTL tests.
New GenesysMasterRouting uses upstream CRIshared fabric with explicitdefault
0local/1remote/allothersunreachable (avoids upstream zero-table unknown→local).
Native master/raw20/native satellite/local SED/KernelInitiator fine3 tests show
4isolated local/remote edges,20cycle pulse widths; destination255 yields unreachable
and0edges. Two-source interface owner selection testPASS, no realDMA/fairnessclaim.
NativeSED timestamp/channel-before-command contract exposed by initialfixture;
staged versionPASS, separate unstaged negative underflow/0edge retained. No core
timing guard weakened. No HW/build/lease/reset/clock/firmware or normal ABI change.
Evidence evidence/genesys-master-backend-offline-2026-11-07/routing-{tests.log,report.json}.
Next safeoffline separate AXI/CSR candidate withnow64/timeunits/order/status before
firmware andGTintegration. PhysicalSFP0 cable question stillpending; no physical
rolechangeadmission fromsimulation. Shared maintenancehold forotherthreadsunchanged.

2026-11-07 reversed roles offline progress: new GenesysMasterBackend wraps
unchanged upstream DRTIOMaster link/packet/controller, strict finewidth3 and2symbol
profile guards.3bounded RTL tests PASS10.334s with actual raw20 codecs/upstream
satellite, KernelInitiator/SED/TTL:1serializedTSCload,4remoteedges20/30/20cycles;
underflow0edges; oldlocalfinewidth0 refused. NoGT/AXI/AUXmasterfirmware/CRIrouter/
CPUtime-unit or physical integration credit, no build/HW/lease/reset/clockwrites.
Kasli satellite config still Pythonconstruction only, physicalcable answerpending.
Evidence evidence/genesys-master-backend-offline-2026-11-07/report.json. Existing
satellite/normalruntime unchanged. Next safe offline separate commonTSCfine3
local/remote CRIroute/arbitration simulation before PSbus/firmware integration.

2026-11-06 explicit user requested reversed DRTIO roles: Genesys ZU master,
KASLI04 satellite (corrected user's Zybo name). Started separate offline candidate;
old Kasli-master/Genesys-satellite profiles/normal images unchanged. Kasli v2.1
satellite125MHz/noWRPLL/noSATA/noEEM config validates and GenericSatellite actual
Python construction PASS with4GTchannels/localLEDs. Upstream satellite uplink is
SFP0, prior Kasli master usedSFP1; physical direct-cable question pending. No
Ethernet switch in DRTIO path. Genesys still needs new master packet/controller,
AUX master firmware/discovery/routing/reset/TSC and CRI routing integration;
existing LocalRTIO finewidth0 differs from Kasli finewidth3, time units must be
reviewed, not blindly reusing localdb. No new build/HW/locks/UART/reset/clock/flash/
OTP/SD action. Details diagnostics/drtio/role-reversal/{plan,kasli04-satellite}.json;
evidence genesys-master-kasli04-satellite-2026-11-06. Next safe offline native
master/controller-vs-satellite simulation; then Dell current3-slot builds. Existing
maintenancehold for otherthreads remains unchanged; no physical role switch yet.

2026-11-01 post-recovery admission reconciliation complete, offline. Practical
OFF/ON+normal physical restoration gate PASS within tested scope; earlier voltage
observation blocker superseded by explicit user practical-test scope. No repeated
power trial needed. Exact vendor-vs-audit source review identifies notification
mismatch: software ESR/EAR persistent writes+FWERR literal, hardware printf then
persistent RMW/FWERR1 set-clear; audit candidate only RAM receipt/loop. Active
vector route UNKNOWN, safe result transport/no-wake UNQUALIFIED, hung-fault case
NOT_TESTED, new handler NOT_ADMITTED. Recovery evidence assertions/pins PASS;
155 prior tests unchanged/not rerun; no HW/leases/implementation/build change.
See docs/PIT_POST_RECOVERY_ADMISSION.md and
 evidence/pit-post-recovery-review-2026-11-01/review.json.
Next safe offline: exact RMW helper/register semantics/order trace and preservation
requirements; no vector binding/notification removal/PMU memory read.

2026-11-01 user-authorized practical plug OFF/ON + normal restore PASS.
Exactly one OFF and one separate ON under continuous Genesys flock/plug lease;
OFF report plus network loss, ON report then exact cable JTAG and expected MAC
runtime returned. No rail/POR measurement; earlier physical-observation block
superseded for this practical scope by explicit user clarification/authorization.
Autoboot is older kernel-bringup without debug services; normal pinned PMU/FSBL/
PL/CPU0/CPU1 restored through volatile JTAG. Full physical TTL/MonInj/analyzer,
9 CoreDMA experiments and ring wrap PASS; Ethernet20/20 ICMP/5 TCP connections/
1080 byte-exact exchanges/1129210 bytes PASS; final management log PASS192.168.2.3.
Two host mistakes preserved: zero-width TTY abort before reset, then stale example
DB192.168.2.16 failed kernel connection before experiment; corrected non-TTY/current
DHCP invocation PASS. No fault retry/power retry cascade. Both claims released.
Evidence evidence/genesys-plug-cycle-2026-11-01/summary.json and raw results.
No flash/SD/OTP/Si writes, no new PMU image/handler trial or hung-load recovery proof.
Next safe offline step: reconcile demonstrated practical recovery with PIT entry/
notification/result-transport gates; do not infer those gates closed by this test.

2026-11-01 normal-runtime read-only check PASS: single ICMP reply at192.168.2.3,
expected MAC02:38:3b:7f:02:0d, then neighbor REACHABLE and standard
artiq_coremgmt log read PASS. Initial DELAY guard stopped before application;
separate claimed continuation observed completed NUD without another ICMP.
Both windows held Genesys flock+unique plug lease, released successfully.
No experiments/reset/config/power/PMU memory/register/UART changes. Returned
ring log shows CPU1 kernel/RPC history, not proof of newly executed experiments,
exact current firmware hash, TTL/DMA correctness or cold recovery.
Evidence evidence/genesys-runtime-readonly-2026-11-01. Read-only readiness stage
complete. Cold/POR qualification still lacks independent physical board-power
observation; operator must provide an observed supply/power-good/POR indication
or attach a suitable measurement before dependent OFF/ON qualification. Existing
relay reports/cached mains measurement and software liveness cannot close it.
No supervisor CONTINUE for that physical-observation block; no handler admission.

2026-11-01 live read-only JTAG PASS: exact cable 210383B7F02DA exposes13
XSDB targets. A53#0/#1 report Running; MicroBlaze PMU reports Sleeping. No clock;
A53#2/#3 Power On Reset is their reported state, not a cold-cycle proof.
Board flock and unique persistent plug lease held7.918s; plug reportsON with
physical confirmation false/measurement freshness UNKNOWN; both claims released.
No target selection/stop/reset/download/register or memory read/UART open/power
switch. Existing hw_server reused without restart. Evidence
 evidence/genesys-jtag-readonly-2026-11-01/report.json and targets.tcl.
Target enumeration is not firmware identity or safe PMU RAM lifetime proof.
Next safe step: bounded normal-runtime identity/network check under fresh shared
claims, verify MAC/address association first; no PMU/APB/GPO access or cold cycle.

2026-11-01 recovery-window review and migration correction: separate OFF/ON
procedure documented in docs/PIT_COLD_RECOVERY_WINDOW.md. Relay ACK/power-field
freshness and USB/ping loss cannot certify board OFF/POR; independent observation
source still unestablished, no cold test executed. Next safe executable step is
read-only live target/runtime identification under shared board/plug claims.
During review found 26 relative submodule gitdir pointers broken by migration;
converted only these local metadata pointers to existing absolute Git dirs.
Both legacy and NVMe git status plus recursive submodule enumeration PASS.
Evidence evidence/nvme-migration-2026-11-01/submodule-repair.json. Earlier HEAD-only
migration validation missed this; tracked submodule source content unchanged.
No hardware/plug/firmware/reset access. No PMU handler admission.

2026-11-01 post-NVMe recovery review: normal-PMU qualifier offline preflight
PASS with fresh exact helper/runtime manifest; 3 restore qualification + 6 actual
reserve tests PASS. Negative-control FAIL text is fully mocked, no hardware run.
Existing qualifier stops/probes/downloads PMU through JTAG; it does not reserve or
switch plug and cannot establish cold/POR recovery. No power/reset/JTAG/UART or
PMU access this turn. Evidence evidence/pmu-restore-post-nvme-preflight-2026-11-01.
Next safe approved offline step: separate bounded cold-recovery orchestration
review with explicit independent OFF/ON observations/stop criteria; no automatic
watchdog/cycle, no handler admission. Storage blocker remains resolved.

2026-11-01: User-authorized NVMe migration PASS. Current checkout moved to
/srv/codex-hil-nvme/artiq-zynqmp/work/artiq-new-wip; original SATA/home paths
remain usable through a symlink. rsync metadata/checksum comparison clean before
cutover; Git HEAD preserved and nine baseline input hashes match. Real 768 MiB
restore reserves allocated and released on NVMe, SATA and system filesystems;
previous storage blocker removed without changing admission thresholds. New
Vivado containers mount NVMe; existing hw_server untouched. Heavy new builds
remain on Dell. No hardware access, programming, reset or power switching.
Evidence: evidence/nvme-migration-2026-11-01/report.json. Migration does not admit
the separate PMU handler trial; recovery qualification remains a separate step.

## 2026-11-01 — affected-filesystem cleanup scope exhausted, storage-owner action needed

Read-only own compiler inventory:165 primary objects3.2MB+108 LTO intermediates56.4MB reside on system device66306, not affected shared device2049. Removing them would not close shared reserve gap. Shared project bytecode2.6MB insufficient and not treated as exclusive. No files removed/moved. Shared available1,287,483,392 vs required1,342,177,280, deficit54,693,888 bytes (~52.2MiB). Evidence `evidence/pit-storage-inventory-offline-2026-11-01`.

Dependent recovery/programming is BLOCKED pending owner freeing shared space (128MiB suggested) or naming a specific approved directory to archive. Do not delete other projects, relocate reserve to another filesystem, relax thresholds or bypass admission. No HW/lease/runtime/frozen changes;155 prior tests unchanged/not rerun. No supervisor CONTINUE for this human storage/ownership block. After action, rerun actual capacity/reserve checks; handler entry remains separately NOT_ADMITTED.

## 2026-11-01 — actual read-only station readiness, storage gap

Genesys shared lease+unique plug reservation held5.324s, then both released. Plug reportsON (not physical/POR proof); exact Digilent USB/UART serial metadata present, UART unopened. Passive expected MAC/oldIP STALE; no network probe/current runtime identity claim. Nine baseline restore inputs hash-match. No power/reset/program/JTAG state/PMU memory/GPO access. Evidence `evidence/pit-readiness-phase-a-2026-11-01`.

Recovery storage not admitted: shared free1,287,987,200 vs required1,342,177,280 (768MiB reserve+512MiB minimum), deficit54,190,080 bytes (~51.7MiB). No reserve allocation or threshold change. Next safe offline step: inventory own disposable compile intermediates only, preserve ELF/maps/build/evidence/frozen/tool/vendor/other-thread data.155 prior software tests unchanged/not rerun. No new-handler/entry/power/recovery trial admission.

## 2026-11-01 — readiness/qualification boundaries consolidated (offline)

Reviewable readiness matrix and bounded proposal added: `docs/PIT_QUALIFICATION_READINESS_2026-11-01.md`, evidence `evidence/pit-readiness-offline-2026-11-01`. Completed offline proof scopes separated from historical physical baseline, present station availability, independent recovery, entry/notification policy and future trial. No blanket trial admission. Existing155 tests unchanged/not rerun.

No HW/lease/plug/code/image/vector/runtime/frozen changes. Next safe approved step Phase A: read-only present readiness under Genesys shared lock and plug reservation, no power switching/reset/JTAG state change/PMU memory/GPO access. Exact identity before bounded normal status/network probes. Phase B recovery window separate/not run; C entry/policy unresolved; D handler trial not admitted. Concrete faults/physical/operator requirements stop dependent work without CONTINUE.

## 2026-11-01 — ROM service/loader static assumptions (offline)

Declared ROM service table0xffd07bc8 is an absolute interface, not ROM byte/execution proof. RAM extension table0xffddf6e0/256 entries initial zero in ELF; dynamic power-hook assignment exists, so no live no-hook inference. Cable-qualified normal loader text downloads/continues PMU then FSBL, no explicit DEBUG_REMAP transaction; no loader/PC/routing observation this turn. Active ROM/remap/exception source remains UNKNOWN. Evidence `evidence/pit-rom-loader-offline-2026-11-01`; review `docs/PIT_ROM_LOADER_REVIEW.md`.

No HW/ROM/APB/WO/reset/vector/image/runtime/frozen change;155 prior tests unchanged/not rerun. Next safe offline step: readiness/decision matrix and non-executing qualification proposal, exact evidence/policy/recovery/ownership boundaries before any isolated entry trial. Passing offline tests is not a trial permit; notification/sleep/recovery remain unqualified.

## 2026-11-01 — static vendor vector-selection trace (offline)

60 vendor C/S units scanned: no named GPO0/DEBUG_REMAP/ffd40010 references. Exact linked startup/vector bodies archived; XPfw_Init stack/BSS/main sequence contains no reviewed remap transaction. Core interrupt/exception-enable and ROM service table declarations do not prove vector source. BSP0xffd00000 vs ELF0xffdc0000 discrepancy preserved, remap UNKNOWN. Official GPO0 WO/all-bit update contract reviewed, no read/write/reset. Evidence `evidence/pit-vector-selection-offline-2026-11-01`; trace `docs/PIT_VECTOR_SELECTION_TRACE.md`.

No HW/image/vector/runtime/frozen changes;155 tests unchanged/not rerun. Lexical absence not no-write/ROM/alias/loader/debug proof. Next safe offline step: ROM service/loader launch/PC assumptions inventory and exact dependency pins, without execution or APB/WO inspection. Exception entry/notification/recovery/sleep/reader lifetime remain unqualified; deployment refused.

## 2026-11-01 — initial PMU config/EE-EIP entry review (offline)

12 target offsetof/sizeof assertions PASS; initial minimal-ELF config fields extracted. Software metadata says UseMmu0, UseInterrupt1, selected exceptions/stack protection1, external break fields0. These are not live/PVR/routing proof. Concrete discrepancy: BaseVectorAddr0xffd00000 vs linked vector aperture0xffdc0000; no correction/relocation attempted. Official MSR/exception documentation reviewed; C_FAULT_TOLERANT remains unknown, conditional second-fault halt is not recovery guarantee. Evidence `evidence/pit-entry-policy-offline-2026-11-01`; review `docs/PIT_ENTRY_POLICY_REVIEW.md`.

No HW/MSR/vector/image/runtime/frozen change;155 prior tests unchanged/not rerun. Next safe offline step: trace original PMU vendor startup/ROM-RAM shadow/vector-selection writes and linked entry assumptions without reading write-only GPO or changing working configuration. Reentry/notification/sleep/reader lifetime/recovery remain unqualified; deployment refused.

## 2026-11-01 — bounded fault-slot interleaving model (offline)

Full PIT Python suite:155 tests PASS.

Abstract atomic in-order model:20 single-writer prefixes and400 nonreturning nested prefix pairs. Nested class379 rejected/20 fullB/one fullA/no mixed; first fault may be overwritten and freshness/session remain absent. Separate forbidden outer-resume class has four structurally accepted mixed records among20 insertion cuts. Replayable witness route2/MSR fromB with ESR/EAR fromA; NOT claimed physically reachable for nonreturning single-core entry. Evidence `evidence/pit-fault-interleavings-offline-2026-11-01`.

No HW/PMU RAM reads/vector/image/runtime/frozen changes. Model assumes completed fences/atomic ordered stores and enumerates only bounded classes, not all hardware interleavings. Next safe offline step: actual PMU configuration/EE/EIP/entry restrictions review, leaving NMI/debug/ROM/platform routing unknowns explicit. No flag/MSR/vector-policy shortcut, deployment or sleep/recovery admission.

## 2026-11-01 — isolated synthetic entry link (offline)

Full PIT Python suite:152 tests PASS.

Standalone object linked alone with bounded synthetic non-PMU map CODE0x10000/256B and SLOT0x20000/64B zero-BSS/aligned8; no remaining relocations/vectors/stack/heap/calls. Exact linked instructions/resolved slot addresses/map/sections/listing checked;64 word mutants and map/symbol/listing controls reject. Actual PMU boundary checker explicitly rejects this fixture. Evidence `evidence/pit-fault-entry-link-offline-2026-11-01`.

No HW/vector/runtime/frozen change; this is not PMU firmware or entry qualification. Next safe offline step: partial/nested entry publication interleaving model and strict decoder, record single-writer requirements and concrete counterexamples. No reentry/notification/sleep/recovery admission; production printf path remains unchanged.

## 2026-11-01 — standalone stackless assembly entry candidate (offline)

Two unreferenced assembly entry sections128B/32 instructions each, MSR/ESR/EAR subset (no EDR), direct u32 fault record stores, two mbar1 and local infinite loop. Dedicated64B/aligned8 NOBITS slot, no vector section/call/stack/SDA/ABI pointer dependency. Exact relocatable ELF section/symbol/instruction/relocation checker and64 word mutants plus metadata controls PASS;149 tests PASS. Evidence `evidence/pit-fault-entry-object-offline-2026-11-01`.

Object only, no linked slot/vector/runtime/HW change. Shared-slot reentry/nested fault exclusion, PMU special-register/privilege/entry/memory/notification/sleep/recovery remain unqualified; existing printf handler unchanged. Next safe offline step: isolated non-runtime link of object with explicit bounded code/slot map and resolved-relocation/no-call/no-stack/no-vector checks, not production image integration. Deployment refused.

## 2026-11-01 — stackless exception-entry contract (offline)

Defined isolated assembly-entry contract without incoming C stack/SDA/argument/callback assumptions, direct linker-owned slot/u32 stores and nonreturn loop. Local startup/core paths and official AMD UG9842024.1 ABI/hardware-exception/mbar references reviewed. Captured MSR is post-entry, no universal fault-PC inference; mbar may wait, not recovery. Evidence `evidence/pit-exception-entry-contract-offline-2026-11-01`; contract `docs/PIT_EXCEPTION_ENTRY_CONTRACT.md`.

No implementation/vector/image/HW changes; existing146 tests unchanged/not rerun. Next safe offline step: unreferenced standalone assembly candidate, qualified snapshot subset only, static clobber/relocation/store/fence/delay-slot/loop review. No vector section/hook or exception-policy shortcut. PMU-specific entry/register/slot/reentrancy/notification/sleep/recovery obligations remain; deployment refused.

## 2026-11-01 — exact minimal fault-writer scope (offline)

Full PIT Python suite:146 tests PASS.

Actual minimal ELF passes separate one-function profile: inlined fault writer440 bytes/110 words, exact body/range and listing; every instruction word mutation rejects. Owned slot/consumed/mailbox/slot states plus BSS/stack ranges pinned, writable zero-BSS/nonoverlap checked, generic layout/mailbox checks PASS. Evidence `evidence/pit-fault-slot-exact-offline-2026-11-01`.

No HW/image/vector/runtime/frozen changes. This is scoped writer/layout consistency only, not whole-image/source/exception entry/stack/physical visibility qualification. Next safe offline step: assembly-entry register/stack/slot ownership contract for isolated audit handler, preserving normal policy and identifying assumptions before any implementation/vector link. Existing printf exception gap remains; deployment/PMU RAM reader admission refused.

## 2026-10-31 — minimal fault-slot audit link fits (offline)

Separate19-custom-unit LTO image PASS/no undefined after excluding six old parallel audit profiles. No source implementation or vendor constraints changed. Original failed25-unit build preserved. Stack range remains4100 bytes, top ffddedf0; fixed service table ffddf6e0, gap2288. Fault slot ffddd400/64B/aligned8/zero-BSS/disjoint mailbox PASS. Inlined writer440 bytes/frame132/no calls/two mbar1 and scoped word stores PASS; digest root2488 bytes/frame332. Evidence `evidence/pit-fault-slot-minimal-offline-2026-10-31`. Existing143 tests unchanged/not rerun.

No HW/vector/main hook/runtime/frozen changes. Old exact gates/stack graph do not qualify this new LTO image. Next safe offline step: distinct exact fault-writer instruction/storage/fence profile with mutations and slot/state/stack/service boundary checks. Exception printf remains unqualified; entry/reentrancy/policy/no-wake lifetime/recovery remain open. Deployment refused.

## 2026-10-31 — direct owned fault slot candidate, full link rejected (offline)

Full PIT Python suite:143 tests PASS; full target link remains FAILED.

Added target-opt-in64-byte BSS slot/direct u32 writer with two mbar1 fences, one-context consumed flag and direct formatter only. Host fence-double O2/sanitizer cases PASS; actual standalone object252 bytes/frame100, slot64/state4, expected formatter dependency, no detected subword stores/indirect calls. Evidence `evidence/pit-fault-slot-offline-2026-10-31`.

Full25-unit cumulative audit link FAILED: PMU_RAM overflow272 bytes, stack ffdde7ec..ffddf7ef overlaps service table ffddf6e0..ffddfadf. No valid new linked artifact; no stack/table/linker relaxation or HW operation. Existing valid/frozen images untouched. Next safe offline step: isolated minimal source closure removing unrelated retained audit profiles while preserving stack/service-table requirements, then fresh link/layout checks. Exception entry/reentrancy/policy/sleep/recovery remain unqualified; deployment refused.

## 2026-10-31 — word-oriented fault formatting/publication model (offline)

Full PIT Python suite:142 tests PASS.

Separate portable64-byte supplied-snapshot formatter and one-shot publisher added. Both routes/all16 masks match host codec; private source snapshot survives callback mutation; all19 publication failure stages return visibility unknown with no retry. Actual standalone target formatter frame68/publisher120, no undefined symbols or detected subword stores. Sanitized native formatting/publication check included. Evidence `evidence/pit-fault-record-offline-2026-10-31`.

No HW/exception entry/vector/image/runtime/frozen changes; existing printf exception path remains unqualified. Callback-based publication is a returning model, not safe exception entry. Next safe offline step: distinct owned64-byte slot/direct target word-writer/fence candidate without callback dispatch, unbound to vectors, plus storage/store checks. Entry/stack/reentrancy/notification/sleep/reader lifetime/recovery remain open; deployment refused.

## 2026-10-31 — proposed word-oriented fault receipt (offline)

Separate64-byte/16-u32 schema and host supplied-snapshot encoder/strict decoder added, distinct from terminal-v1.140 tests PASS, both routes/all16 masks, invalid headers/masks/reserved/session/type/range/length controls. Session words fixed0: NO nonce/image binding. Decoder claims no hardware/sleep/recovery/access proof. Evidence `evidence/pit-exception-contract-offline-2026-10-31`; contract `docs/PIT_EXCEPTION_RECEIPT_CONTRACT.md`.

No HW/handler/entry/vector/runtime/frozen change. Existing exception printf byte-store gap remains. Next safe offline step: portable word-only supplied-snapshot formatter/writer and torn/error tests plus actual target object store/stack checks. Actual exception entry/stack/reentrancy/notification policy/sleep lifetime/recovery remain separate open obligations; deployment refused.

## 2026-10-31 — static exception/vector inventory (offline)

Four ELF vectors/targets and22 IRQ table entries decoded; IRQ frame80 with indirect handler dispatch, hardware exception frame28 calls xil_printf104 and error RMW then loops, software exception records ESR/EAR/error then loops. Concrete gap: linked xil_printf has stack sbi at ffdcd718/ffdcd790; actual word-store checker rejects as expected. Normal792-byte/word-store model does not qualify these paths. Evidence `evidence/pit-exception-inventory-offline-2026-10-31`.

No HW/fault injection/live vector or recovery observation, no image/runtime/frozen change. Existing137 normal-path tests unchanged, not rerun. Next safe offline step: separate word-oriented audit-only fail-stop exception-receipt contract, without printf/UART or changing normal vector/exception policy. No deployment; exception stack/ROM/NMI/debug routing/entry/image trust/reader lifetime/recovery remain open.

## 2026-10-31 — conditional normal-path stack model (offline)

Final full PIT suite:137 tests PASS.

Exact-image call model covers28 reachable functions and reviewed indirect callback-register bindings. Conditional normal peak792: root336+capture156+SHA300+swap0; sequential calls use maximum, not sum. Prologue allocation checks and graph cycle/missing-binding/frame refusal controls added. Evidence `evidence/pit-digest-stack-offline-2026-10-31`.

Coverage finding: prior29-body gate did not include reachable fence. New separate model adds exact fence body/range/listing and six word mutants; old frozen gate is unchanged and not retroactively upgraded. Initial fixture tests exposed missing fence and were corrected. No image/HW/runtime changes. This remains conditional normal-path arithmetic, not generic CFG/indirect-dataflow, total stack or exception ownership proof. Next safe offline step: exception/NMI/debug/error entry/handler dependency inventory for this ELF; no exception injection. Entry/image trust/no-wake reader/recovery remain open.

## 2026-10-31 — frozen concrete digest-root replay (offline)

54 files plus inventory copied into two separate locations; isolated replay reports identical,61 negative controls rejected. Independent inventory SHA-256 `2812eff93bc6cef8b2bd05f151d7233cde3c3ba5a4121f7c7b0346534a6cb782`. Evidence `evidence/pit-digest-root-frozen-offline-2026-10-31`. Existing133 tests unchanged; no implementation/gate/HW/runtime/frozen-prior changes.

No deployment or new physical claim. Next safe offline step: normal-path stack/call-graph analysis including exact concrete indirect callback bindings. Caller entry/exception/interrupt/debug/error frames and hung callback recovery remain separate unqualified obligations; image trust, entry protocol and no-wake reader lifetime remain open.

## 2026-10-31 — exact digest-root gate (offline)

Full PIT Python suite:133 tests PASS.

Distinct actual-ELF profile PASS:29 bodies/1737 instruction words,64 SHA constant words and owned storage/ordered-adapter ranges pinned. All instruction/constant word mutations,52 changed-file controls and range/listing/schema/profile/execution refusals covered.41 project C/header +8 helper +3 artifact pins. Evidence `evidence/pit-digest-root-gate-offline-2026-10-31`.

Count correction: prior build manifest has23 fresh custom C compile commands, not24 stated in preceding prose; image/source hashes unchanged. Exact scope is23 C+18 headers. No HW/runtime/frozen changes. Next safe offline step: freeze/relocate52-input closure with external inventory anchor and tamper controls. Exact consistency is not generic CFG, vendor provenance, full-stack/exception, live configuration or hardware admission; image trust/entry/no-wake reader/recovery remain open.

## 2026-10-31 — concrete digest audit root (offline)

Separate opt-in root binds IRQ/raw-PIT ordered adapter/owned mailbox callbacks and digest composition, then terminal loop; no main hook. Fresh24-unit C/LTO link PASS/no undefined. Lifecycle/adapter/compose inline into root frame336; capture156+SHA300 yield scoped792, not whole stack.29 scoped word-store and layout/mailbox checks PASS;126 tests PASS including optimized/sanitized binding/guard doubles. Evidence `evidence/pit-digest-root-offline-2026-10-31`.

No HW operations or runtime/frozen changes. Old exact gates intentionally unqualified for this artifact. Next safe offline step: distinct exact instruction/storage/constants/source-bound gate and mutation tests for concrete new image. Image-input trust, entry protocol, exception/full stack, no-wake reader lifetime and arbitrary-hang recovery remain open; deployment refused.

## 2026-10-31 — same-invocation digest composition (offline)

New composition owns local digest/MSR observation state, snapshots nonce/image/callback inputs and accepts no caller sample hash. Publishes terminal only after consistency checks; hash failure stays fail-closed even when final IRQ-unproven overrides lifecycle result. Full125-test suite PASS plus strengthened focused test across six64-bit nonces/12 scenarios. Actual standalone target composition frame244, expected three dependencies, no detected subword stores. Evidence `evidence/pit-digest-compose-offline-2026-10-31`.

No HW/runtime/frozen changes. No concrete read-order/raw MMIO/IRQ/mailbox/root binding yet; scoped standalone SHA path828 is not total stack. Next safe offline step: separate concrete audit root with ordered read adapter, callback/owned mailbox binding and nonreturn terminal, then fresh C/LTO/store/stack review. Image input/trust/exception/no-wake lifetime/recovery remain open; deployment refused.

## 2026-10-31 — digest-aware terminal adapter (offline)

Separate private terminal-v1 adapter consumes internal digest state plus lifecycle/MSR observations, checks presence/status consistency and copies a privately built candidate only on success. Hashfailure5/rejected/unknown statuses fail closed without output writes; no v1 extension.124 tests PASS. Actual standalone target frame140, expected terminal builder dependency only, no detected subword stores. Evidence `evidence/pit-digest-terminal-offline-2026-10-31`.

State contains no nonce, so adapter cannot independently establish same-session provenance; caller must own/record all inputs. No HW/runtime/frozen changes. Next safe offline step: distinct composition owns digest lifecycle state and MSR forwarding observations from one invocation, fail-closed hash failures and terminal publication only after adapter success; correlation/order tests then new root link. Hook/image input/trust/exception/lifetime/recovery remain open; deployment refused.

## 2026-10-31 — digest-aware lifecycle candidate (offline)

Separate returning lifecycle reserves state before callbacks, runs private capture/hash/publication, copies internally produced digest and observes final MSR afterward. No caller sample-hash input. Explicit hash-failure status5 is NOT admitted into terminal-record v1. Final policy failure remains IRQ-unproven even with valid intended-snapshot digest.123 tests PASS including real C digest correlation/failure/order/reentry and sanitized hash-failure double. Actual standalone target frame128, expected capture dependency only, no detected subword stores. Evidence `evidence/pit-digest-sleep-offline-2026-10-31`.

No HW operations, runtime/terminal/root integration or frozen changes. Scoped standalone lifecycle+capture+SHA frame584 is not total stack. Next safe offline step: distinct terminal composition consuming internal digest/recorded MSR outcomes; hash failure must fail closed or use separately versioned receipt, never silently terminal-v1 status5. Then fresh root LTO/store/stack review. Hook/image-digest delivery/trust/exception/lifetime/recovery remain open; deployment refused.

## 2026-10-31 — linked private digest dependencies (offline)

Fresh19-unit small C/LTO audit ELF PASS, no undefined symbols. New API retained separately: capture frame156 calls collector92, SHA300 and publisher104; SHA calls local swap0. Same stack+32 record passed to hash/publisher; SHA constants match ELF/source. Five scoped word-store checks and layout/mailbox PASS. Scoped SHA path456 excludes caller/callback/exception frames. Evidence `evidence/pit-capture-digest-link-offline-2026-10-31`. Existing121 implementation tests remain dated, unchanged.

No HW operations or runtime integration; old IRQ root still uses old lifecycle. New artifact is not admitted by older exact gates. Next safe offline step: distinct digest-aware lifecycle/composition using internally computed sample digest, final MSR after hash, failure/caller-hash substitution tests, then fresh root link. Hook, image-digest delivery/trust, exceptions, reader lifetime and recovery remain open; deployment refused.

## 2026-10-31 — private capture/digest/publication candidate (offline)

Full Python PIT suite: 121 tests PASS.

Separate one-shot API collects into owned local snapshot, computes its canonical SHA256 and publishes the same record. Digest retained privately identifies intended bytes on publication-unknown; read/hash failures expose no digest or publication. Host checks eight read failures,15 publication-stage failures, byte-exact success/hash, nested-use/no-retry and invalid-state controls; explicit hash-failure doubles under ASan/UBSan PASS. Standalone target frame156 with three expected dependencies and no detected subword stores. Evidence `evidence/pit-capture-digest-offline-2026-10-31`.

No integration with lifecycle/status/terminal root or frozen profiles; no HW operations. Scoped capture+SHA standalone stack subtotal456 is not whole-stack/exception proof. Next safe offline step: separate small C/LTO audit link and concrete call/store/stack inspection before new lifecycle integration. Hook/image-digest delivery/trust/exception/reader lifetime/recovery remain open; deployment refused.

## 2026-10-31 — fixed sample SHA-256 candidate (offline)

Added separate C fixed-48-byte sample SHA-256 candidate with nonce/header validation, private volatile-word snapshot and little-endian digest-word output. Optimized host matches hashlib for 258 records; rejection/overlap/alignment controls and ASan/UBSan canonical vector PASS. All 119 Python tests PASS. Actual standalone MicroBlaze object has no undefined helper or detected subword store; frame300, swap frame0. Evidence `evidence/pit-sample-sha-offline-2026-10-31`.

Not integrated into capture/publication/runtime, not LTO-linked or whole-stack/exception qualified. No HW operations/frozen-profile changes. Next safe offline step: separate snapshot-owning capture+digest+publication API, ensuring same private words and failure classification, then fresh linked/store/stack review. Hook/digest delivery/trust/exception/reader lifetime/recovery remain open; deployment refused.

## 2026-10-31 — digest producer contract (offline)

Defined canonical sample SHA-256 input: completed 48-byte version1/nonce/eight-value record in little-endian form, same private immutable snapshot as publication. Image identity is SHA-256 of exact final external ELF bytes, avoiding embedding a self-hash. Host reference and vectors added; 117 Python tests PASS. Evidence `evidence/pit-digest-contract-offline-2026-10-31`; contract `docs/PIT_DIGEST_PRODUCER_CONTRACT.md`.

Current caller sample_digest is not a target producer/correlation proof; capture snapshot is local, so new API/pipeline is required. Publication-unknown may identify intended bytes but never visibility. No target SHA or digest delivery protocol, no HW operations or frozen profile changes. Next safe offline step: separate bounded SHA-256 candidate/vector and PMU word-store/stack checks before snapshot integration. Hook, trust, exception, no-wake lifetime and recovery remain open; deployment refused.

## 2026-10-31 — initial IRQ configuration traced (offline)

ELF field ffdd8b94 = UseMsrInstr offset44 in XMicroblaze_ConfigTable ffdd8b68/0x138, initial u32 value1. Actual-target static assertions confirm layout; BSP initializer/macros/CfgPtr and linked direct load agree. Would select msrclr only if loaded unchanged; no live state or immutability claim. Lexical references cover 397 project/BSP files (20 matches), not alias/vendor/debug/DMA writer exclusion. 115 Python tests PASS. Evidence `evidence/pit-irq-config-offline-2026-10-31`.

No HW operations or frozen gate changes. Next safe offline step: define image/sample digest production and canonical sample bytes/ordering; current caller-supplied hashes have unqualified provenance and correlation. Hook, exception/whole-stack, reader no-wake lifetime and arbitrary-hang recovery remain open; deployment refused.

## 2026-10-31 — frozen linked IRQ replay (offline)

Two isolated copies of the IRQ closure (43 files plus inventory each) produce identical audit reports; all 50 negative controls reject. Independent inventory SHA-256 `1b06e40bbdc63f7db960f97dc394593f68ddc612687b96ec977ea1aed4f4a408`. Evidence `evidence/pit-irq-frozen-offline-2026-10-31`. Existing 113-test result unchanged; no implementation/gate or HW operations this turn. Earlier frozen profiles untouched.

Content consistency only, deployment refused. Next safe offline step: trace helper config-read ffdd8b94 through ELF data and BSP initialization, distinguishing initial bytes, later writes and unobserved live state. Hook, digests, exception/full-stack, reader no-wake lifetime and recovery remain open.

## 2026-10-31 — exact linked IRQ gate (offline)

Distinct IRQ profile passes on actual ELF: 20 bodies/1008 instruction words, owned storage/mailbox checks, 30 project source/header + eight helper + three artifact pins. 113 Python tests PASS: 12 labeled IRQ/helper mutants, every scoped word mutated, 41 file tamper controls and stale-listing/storage/profile/deployment refusals. Evidence `evidence/pit-irq-gate-offline-2026-10-31`.

Both static linked-helper paths/configuration-read address are pinned; live flag contents/exception behavior are unobserved. Project pins do not qualify vendor build provenance; exact bytes do not prove generic control flow or whole-path safety. No HW operations or new admission. Next safe offline step: frozen relocated replay of this distinct closure, preserving prior frozen images. Request hook/digest origins/exception/lifetime/recovery remain open.

## 2026-10-31 — linked concrete IRQ audit root (offline)

Separate IRQ-binding root and fresh 17-custom-unit C/LTO image PASS, no undefined symbols; 106 Python tests PASS including optimized/sanitized host guard/binding doubles. Actual linked layout/mailbox and five scoped word-store checks PASS. Evidence `evidence/pit-irq-binding-offline-2026-10-31`.

Finding: linked disable helper comes from BSP xil_exception.c, with configuration-selected msrclr or mfs/andi/mts paths; it is not the prior standalone .S helper. Both static paths clear IE2, live selection unobserved. IRQ root28 + mailbox28 + MMIO296 + disable forwarder28 + callback8 = 388-byte scoped subtotal, not total stack/exception proof. No HW operations or deployment. Next offline step: distinct exact instruction/storage/source-bound gate with mutants for both helper paths and callback bindings. Existing frozen profiles unchanged; digest, hook, exception, lifetime and recovery gaps remain.

## 2026-10-31 — concrete IRQ callback candidates (offline)

Added separately opted-in MSR observation and interrupt-only-disable callback candidates, with NULL-context guards, aligned output and compiler memory barriers. Actual standalone MicroBlaze compilation PASS; observer 44 bytes/no frame, disable 60 bytes/8-byte frame/one helper relocation. Separately compiled maintained helper clears IE mask 0x2, preserving exception-enable. All 105 Python tests PASS, including host-double rejection/read-clear-read contracts and target opt-in rejection. Evidence: `evidence/pit-irq-callback-offline-2026-10-31`.

Not linked or bound into any existing root; frozen mailbox closure unchanged. No HW operations. Compiler barriers do not establish bus ordering or exception exclusion. Next safe step: distinct audit root binding these callbacks, fresh small C/LTO link and actual linked callback/helper inspection. Request hook, digest provenance, exception/whole-stack, no-wake consumer lifetime and arbitrary-hang recovery remain open; deployment refused.

## 2026-10-31 — frozen owned-mailbox replay (offline)

The owned-mailbox closure is frozen in two local locations: 40 files plus inventory each. Isolated relocated replay reports are identical; all 47 negative controls reject. Inventory SHA-256 `b4b4b0c3270c2d370625f2abc250ee7535424f27ef1304836312b56b30105f98`. Evidence: `evidence/pit-mailbox-frozen-offline-2026-10-31`. Existing 104-test result unchanged; no gate/implementation change or HW operation this turn.

Content consistency only; no new deployment, external RAM-read, sleep, recovery or whole-path callback claim. Next offline step: inspect and qualify concrete MSR/interrupt-disable audit callbacks in a separate profile, preserving this frozen closure. Digest provenance, request hook, no-wake consumer lifetime and arbitrary-hang recovery remain open.

## 2026-10-31 — owned mailbox exact instruction gate (offline)

Separate mailbox profile passed against the actual linked ELF: 16 function bodies / 911 instruction words, owned storage and mailbox layout checked; 27 source/header + eight helper + three artifact pins. All 104 Python tests passed (19 labeled instruction mutants, every scoped word mutated, 38 file tamper controls). Evidence: `evidence/pit-mailbox-flow-gate-offline-2026-10-31`.

Exact pins provide build-specific consistency only, not generic flow proof or transitive callback/exception qualification. Gate always refuses deployment. No hardware operation this turn; normal runtime physical claims remain dated and unchanged. Next safe step: frozen relocated replay of this closure. PMU hook, physical MSR/disable callbacks, digest production, no-wake reader lifetime and recovery remain open.

# Genesys ZU-5EV — status portu ARTIQ

## 2026-10-31 — owned mailbox audit root linked offline

Newroot validatesfreshplan/NULLcontexts/emptycallbacks, preparesownedslots and
binds4wrappers before rawauditroot.15customC LTO/noUND/16scopedwidth/mailboxlayout
PASS;slots2x32B disjoint/mailbox144B.97PITtests/21hostdoublecasesPASS. Readsubtotal
376/barrier416NOTtotal;MSR-disable/hashorigin/exceptionsunqualified. Oldpinsreject/
new27-sourceheaderclosure needed. NoHWoperations/runtimehook/consumer/admission.
Next exactslot-wrapper-fencebinding/sequence mutations+closure.
Evidence `evidence/pit-mailbox-binding-offline-2026-10-31`.

## 2026-10-31 — bounded word mailbox callbacks offline

96PITtests/O2+ASanUBSanPASS;actualCpublishers15/27steps/byteexact;42invalid-stage
injections+4fenceerrors/order/bounds/reentry/one-shotcontrols. Targetwrappers bind
ownedwordarrays/NULLcontext/mbar1;nativeobjectsnosubwordstores. No fullLTO/entry
binding or HWoperations thisturn(accessandpowercontrolavailable). MailboxABI144B
unchanged/unionviewsnew/oldheaderpinsstale. Next separateauditbinding+LTO/layout/
stack/callreview;new26-sourceheaderclosure. No consumer/recovery/DDR admission.
Evidence `evidence/pit-mailbox-publication-offline-2026-10-31`.

## 2026-10-30 — image-owned mailbox allocation offline

Fresh12custom-unit LTO/noUND/648projectcodepins/static mailboxlayoutPASS.
144B BSSffddc520(samples48)+ffddc550(terminal96),aligned8/disjointstacktelemetry/
sizedstorage;6160Bbelowtable.93PITtestsPASS. Heapboundssymbolsabsent/dynamicheap
exclusionOPEN;no producer/consumer/hook/HW/admission. New22-sourceclosure needed.
Next offline boundedwordpublicationcallbacks+offset/one-shot/reentrycontrols.
Evidence `evidence/pit-mailbox-allocation-offline-2026-10-30`.

## 2026-10-30 — corrected MMIO audit frozen and replayed offline

Two32-file+inventorycopies/identicalisolatedreplayPASS;39tamper/missing/extra/
symlink/anchor/executecontrolsreject. IndependentinventorySHA required before
trust;readonlymodesnotsecurity. Oldsnapshotsretained/noHW/admission. Next offline
image-owned sample-terminal mailbox symbols/alignment/nonoverlap requirements.
Evidence `evidence/pit-mmio-word-frozen-offline-2026-10-30`.

## 2026-10-30 — explicit word-init MMIO bound gate offline

89PITtests/actualELF20source-header+7helper+3artifactgatePASS;648projectwords
pinned/scopedwidthPASS.30filetamper/19labeled+648wordmutants/cross-profile6reject.
No genericCFG/dataflow/vendorcallback/exception proof; deploymentalwaysrefused.
NoHW/admission. Next separatefrozen20+7+3closure/relocatedreplay+tampercontrols.
Evidence `evidence/pit-mmio-word-gate-offline-2026-10-30`.

## 2026-10-30 — explicit record word initialization removes library call

82PITtestsPASS;freshLTO/noUND/layout/scopedwordstoresPASS. Entry12volatileword
loop/eightpins;11directcalls/no memset. Fourcounter-stride-width-librarymutants
reject. Frame296+52+0=348NOTtotal. Libraryretainedelsewhere/indirectpathsOPEN.
NoHW/admission. Oldpinsreject/oldworking-sourcehashesstale bydesign, not repinned.
Next newword-initMMIO20source-headerclosure/profile/refusalgate.
Evidence `evidence/pit-capture-word-init-offline-2026-10-30`.

## 2026-10-30 — MMIO exact pins pass; library byte paths remain open

82PITtests/16labeled+712singlewordmutants reject;actual ELF ninebodypinsPASS.
This is exact byte/range consistency, NOT genericCFG/dataflow. New transitive
review found librarymemset sbi paths; whole-path storewidth qualificationFALSE.
Entrycalluses48bytes/SP+28 but alignment branch proof unclosed. NoHW/admission.
Next explicit volatileword initialization in pit_capture/newLTO/no memsetcall.
Evidence `evidence/pit-mmio-flow-controls-offline-2026-10-30`.

## 2026-10-30 — concrete MMIO audit composition linked offline

Fresh11custom-unit LTO link/noUND/layout/scopedwordstoresPASS. Separateentry
binds concreteMMIO callback under NULLcontext/unsettransport/unconsumedguards;
rawone lwi/oneoutputswi. Frames292+52+0=344NOTtotal;6304Bstackheadroom.
78PITtestsPASS. Oldflowprofilesreject/newwholeflowgateunqualified. NoHW/admission.
Next separatebinding/address/load/storemutationcontrols+closure.
Evidence `evidence/pit-mmio-linked-offline-2026-10-30`.

## 2026-10-30 — concrete PIT raw callback and draft trial plan offline

78 PIT tests PASS; anonymous-memory host test couples exact4address raw callback
to ordered8read adapter. Explicit MB audit-opt-in; nativeone lwi/one output swi/
return/noUND. No bus-error/hang recovery, runtime integration or HW execution.
One-shot plan enumerates new image/mailbox/recovery/lifetime/restore gates; none
relaxed. Next fresh audit LTO integration/static controls. Old pins unchanged.
Evidence `evidence/pit-mmio-backend-offline-2026-10-30`.

## 2026-10-30 — one physical status-only PMU read PASS

Exact cable/PSU/AP0 readGLOBAL_CNTRL0xffd80000 once =>0x00018812/MB_SLEEP1
sampled.76 PIT tests PASS/Tcl identity-read bounds; pre/postEthernet+MACPASS.
Shared Genesys+plugleases released; normal runtime192.168.2.3 retained. NoRAM/
writes/reset/stop/program/powercycle/PIT/DDR test. Narrow status transport stage
complete; continuous sleep/recovery/mailbox/localbackend remain unqualified.
Evidence `evidence/pmu-status-only-hardware-2026-10-30`.

## 2026-10-30 — normal runtime physically restored after plug ON

Cold-start normal PMU/FSBL/PL/CPU load and TTL/CoreDMA/analyzer/MonInj/Ethernet
PASS192.168.2.3/MAC02:38:3b:7f:02:0d;76.209s shared Genesys window, plug reserved,
both leases released/supplyON. Initial parked-PMU bootstrap refused before action:
no MicroBlaze target; read-only topology confirmed generic PMU then existing cold
JTAG boot sequence succeeded. Failure/refusal retained. No PIT/DDR/flash/Si writes.
Next offline bounded status-only observer/pins/negative controls, no RAM/writes.
Evidence `evidence/genesys-normal-start-hardware-2026-10-30`.

## 2026-10-30 — owner-mapped Genesys plug enabled

Owner confirms Zigbee plug supplies only devkit, initially OFF, authorizes ON.
Shared Genesys flock+plug reservation held; CLI ON delivered/status reportsON.
Both leases released. No OFF/cycle/board-access/programming; power-field freshness
unknown/actual boot not checked. Independent load mapping gap narrowed, physical
recovery/automatic ON watchdog not qualified. Evidence `evidence/genesys-zigbee-on-2026-10-30`.

## 2026-10-28 — independent physical recovery mapping missing

Read-only workspace inventory found conditional PMU debug restore and historical
user-reported reboot recovery, but no verified Genesys-mapped independent power/
reset actuator in reviewed material. No HW access. Owner information needed:
actual independent actuator/connection or manual physical power-cycle availability.
Then review recovery effect/restoration before physical diagnostic; no admission.
Evidence `evidence/pit-independent-recovery-inventory-2026-10-28`.

## 2026-10-28 — observer/session offline stage complete

21pins/3historical source manifests verified; fresh archived replay identical.
72-test PASS remains dated. Strict samples/sticky lifetime/one-shot session
correlation complete within software scope; no authentic physical transport,
continuous no-wake lifetime or independent hung-load recovery qualified.
No HW/admission or next physical step scheduled. Prerequisite: concrete independent
recovery availability/restoration and separately reviewed status-only transport.
Evidence `evidence/pit-observer-session-checkpoint-2026-10-28`.

## 2026-10-28 — archived C session replay offline

11 archived actual-C fake-transport outputs/hash verified;33 correlations retain
statuses and sticky wake/debug invalidation.44 mixed/torn controls reject. No new
C/HW execution or admission.72-test checkpoint unchanged. Next consolidated
observer/session handoff with source/archive pins and physical blockers.
Evidence `evidence/pit-session-c-replay-offline-2026-10-28`.

## 2026-10-28 — session/image/terminal correlation offline

72 PIT tests PASS. One-shot content correlation rejects mixed nonce/image/sample/
torn snapshots/duplicates; validity remains separate and sticky after events.
Valid receipt cannot restore lifetime or grant RAM/deployment. No HW/backend/
gate change. Next offline replay archived actual-C fake-transport traces.
Evidence `evidence/pit-session-correlation-offline-2026-10-28`.

## 2026-10-28 — sticky observation lifetime model offline

68 PIT tests PASS;2801 sequences(length0..4) preserve event invalidation and
unconditional no-RAM/no-deployment. Bad samples/unknown events poison session;
late sleep/report mutation cannot revive it; close irreversible. Caller-fed
model is not physical event coverage. NoHW/admission. Next supplied receipt/
image/session correlation offline, retaining separate trust/lifetime limits.
Evidence `evidence/pit-sleep-lifetime-offline-2026-10-28`.

## 2026-10-28 — candidate event-to-interval map offline

Exact rebuilt ELF/symbol/disassembly pinned; eight event classes reviewed.
Linked PM capabilities remain; no terminal-runtime execution inferred. RAM
exception inventory13functions/148memory/88unresolved controls, ROM mapping
unknown. External wake/debug/reset/fault policy unexcluded. No HW/admission.
Next offline consumer lifetime invalidation model, no executor.
Evidence `evidence/pit-candidate-wake-map-offline-2026-10-28`.

## 2026-10-28 — status-only observer contract offline

64 PIT tests PASS; strict single supplied MB_SLEEP sample parser reports only
active/sleep/unknown. Failed-read output/claim injection rejected, RAM admission
always refused. No transport/executor/HW/profile change. Next exact candidate
wake/exception/reset/debug source-to-interval mapping.
Evidence `evidence/pit-sleep-observer-contract-offline-2026-10-28`.

## 2026-10-28 — exact MB_SLEEP semantics and polling race reviewed

UG1087 exact entry confirms RO bit16 active0/sleep1 at0xffd80000; Dont_Sleep0
requests wake. Register semantics gap narrowed, transport/lifetime not qualified.
Abstract endpoint-poll model7/8 interior-wake counterexamples; not HW behavior.
Existing RAM/debug-restore scripts reviewed only. NoHW/admission. Next offline
status-only observer contract/fail-closed interval admission, no executor.
Evidence `evidence/pit-sleep-status-race-offline-2026-10-28`.

## 2026-10-28 — sleep/recovery feasibility review offline

UG1085 external-RAM restriction/cooperative IPI protocol reviewed. Header exposes
MB_SLEEP bit16 at0xffd80000, encoding only; exact UG1087 semantics retrieval
incomplete and status-to-RAM wake race remains. No independent hung-load recovery
qualified. No HW/admission. Next exact register definition + observer/race review.
Evidence `evidence/pit-sleep-recovery-feasibility-offline-2026-10-28`.

## 2026-10-28 — RO rebuild review stage consolidated

Nine hash-bound evidence rows/seven open admission obligations verified; frozen
relocated RO audit replay PASS with independent inventory anchor. 70-object
rebuild has six explicit timestamp load differences; archives reused. No HW or
admission. Current checkpoint updates old profile counts without repinning it.
Next offline sleep-observation/independent hung-load recovery feasibility review.
Evidence `evidence/pit-rebuild-checkpoint-2026-10-28`.

## 2026-10-28 — all rebuilt objects linked; six timestamp bytes differ

70 new objects linked; three PT_LOAD descriptors match, exactly six changed
payload bytes accounted in unique DATE/TIME fields. Four hostile accounting
controls reject. No UND/layout/RO-v2 flow/bound gate PASS; inputs stable. BSP/
runtime archives reused; no whole-image identity/provenance/HW/admission claim.
Next consolidate rebuild evidence and remaining backend/recovery/visibility gaps.
Evidence `evidence/pit-full-object-relink-offline-2026-10-28`.

## 2026-10-28 — vendor rebuild completed with timestamp difference

60 units/235 full dependencies captured stable pre/post. 59 native inventories
match; all 60 scoped relocations match. Only xpfw_main .rodata differs within
DATE/TIME banner fields; exact offsets/strings recorded, no normalization.
First stop preserved; no identical-build claim/HW/admission. Next controlled
70-object LTO link and explicit PT_LOAD difference accounting.
Evidence `evidence/pit-vendor-recompile-offline-2026-10-28`.

## 2026-10-28 — custom LTO relink load image agrees offline

New ten-custom-object link matches all three PT_LOAD descriptors/payloads
(103376 bytes); whole ELF differs. Inputs stable pre/post, ten resolved archive
paths agree, no UND; layout/RO-v2 flow/bound gate PASS. Vendor objects/BSP reused;
no whole-build or HW proof. Next fresh vendor-unit dependency/native comparison.
Evidence `evidence/pit-custom-relink-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — ten custom units recompiled offline

Native allocatable code/data and scoped relocations match in all ten fresh
fat objects; 26 dependency hashes stable before/after full -M/-MD capture.
0/10 whole-object hashes match; LTO/final ELF equality not claimed. Native-byte
mutation detected. First debug-inclusive relocation comparison rejected and
retained. No HW/gate admission change. Next new LTO link/loadable-byte comparison.
Evidence `evidence/pit-custom-recompile-offline-2026-10-28`.

## 2026-10-28 — build-input provenance gaps recorded offline

18 frozen custom-source matches; current 70 objects/10 mapped archive paths/
7 tools/1665 header superset inventoried with no missing paths. These are
post-build observations, not build-time ancestry. MMD omitted system headers;
vendor/BSP/tool runtime provenance and independent rebuild remain incomplete.
No HW/DDR admission. Next fresh ten-unit compile with full dependency capture.
Evidence `evidence/pit-build-input-review-offline-2026-10-28`.

## 2026-10-28 — frozen RO-context v2 replay offline

Two isolated relocated copies yield identical audit PASS; nine tamper/inventory/
symlink/execute controls reject. 30 files + inventory per copy, pinned independent
inventory SHA recorded in evidence. No live-repo imports; old snapshots preserved.
No HW or DDR admission. Next offline build-input/provenance dependency review.
Evidence `evidence/pit-ro-frozen-replay-offline-2026-10-28`.

## 2026-10-28 — separate RO bound audit gate offline

60 PIT tests PASS; actual RO-context ELF passes explicit v2 gate with exact
18-source/header + seven-helper + three-artifact closure. All 28 changed pins
reject before structural checks; profile/claim/execute/deployment controls PASS.
Old v1 unchanged. No HW/backend/DDR admission. Next isolated v2 snapshot replay.
Evidence `evidence/pit-ro-bound-gate-offline-2026-10-28`.


## 2026-10-28 — RO-context-v2 linked controls offline

57PITtestsPASS;actualnewELF12calls102entrybranches/read14branches/adapterrequired
prefix+30criticalROwordsPASS. Nineaddress-budget-state-outputmutants andboth
crossshapeselectionsreject. Forwarded-v1preserved/no gate admission extension.
NoHW/targetchange. Next new18-source ROauditclosure/selectv2/alwaysrefuse
deployment. Evidence `evidence/pit-ro-flow-controls-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — RO adapter integrated in audit context

56PITtestsPASS;compositionprepare/bindROcontext/prearmedreject,9C->Pythonpairs.
Targetentryrequiresadapter;fullnewLTOlink/layout/noUND/wordstoresPASS. Internal
292+52=344NOTtotalstack. PlanABI/flowchanged/oldgaterefuses;noMMIO/backend/HW.
Next newROreadbranch/address/count/state mutationcontrols beforeauditgate.
Evidence `evidence/pit-ro-target-context-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — strict RO/status composition offline

55PITtestsPASS;11actualCfakecases(success/8transporterrors/WOaddress/preexhausted
budget),allerrorsREAD_FAILED/zerosamplewrites,Pythonreceiptcrosscheck. Noextra
rawcall/retry/reprepare/reentry. NoHW/productiontargetchange;hostfixturewiring
only. Next explicitROtargetauditcontext/link/stackchecks. Evidence
`evidence/pit-ro-composition-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — concrete RO transport contract offline

54PITtestsPASS;Csequence-limitedadapter8orderedcountercalls/noextra/WO/order
rejection/noreentry/noretry/erroroutputnotpublished. MBstandalonewordstores/no
UND/frame44NOTtotal. No actualMMIO/walltimebound/profileintegration/HW. Next
fakecompositioncouplingbeforetargetlink. docs/PIT_RO_ADAPTER_CONTRACT.md;
`evidence/pit-ro-adapter-contract-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — consolidated PIT qualification handoff

19-rowpinnedmatrixseparatesOFFLINE/STATIC/HISTORICAL_HW/UNKNOWN/NOT_RUN.
53hosttests+staticlink+frozenreplayremain scopedPASS;newcounterprofileNOTDEPLOYABLE/
fullDDRNOT_RUN_NOT_ADMITTED. LastnormalHWrestoreOct27NOTfreshhealthcheck.
ADMISSION_STATUSentrypointupdated/oldGPO0inferencewithdrawn/historypreserved.
NoHW/newtests/codechange. Next offline concrete ROadapter/access-return contract,
keeping physicalblockers explicit. See docs/PIT_QUALIFICATION_CHECKPOINT.md and
`evidence/pit-qualification-checkpoint-2026-10-28`.

## 2026-10-28 — frozen input relocation replay offline

Two29file/1.8MBsnapshots replay fromunrelatedcwd withidenticalreports;8negative
controlsPASS includingnestedinventoryfile/symlink/externalpath/execute. V2tightens
v1inventory-namefilter;v1retained. Filesreadonlynot tamperproof;notvendorbuild
closure. NoHW/productioncodechange. Next consolidatedqualificationmatrix/handoff.
Evidence `evidence/pit-frozen-audit-replay-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — bound composition audit gate offline

ActualELF16customsources7helpers3artifacts/layout/flow/storeauditPASS;53PITtests
PASS incl26changedinputs/forgedflags/missingclosure/CLIexecuterefusal. Deployment
ALWAYSrefused/oldhardwaregaterejects. NOTfullvendorbuildclosure/provenance. NoHW/
targetchange. Next localfrozeninputsnapshot/relocatedaudit replay. Evidence
`evidence/pit-composition-bound-gate-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — new composition linked-flow qualification offline

ActualELF12directcalls/97entrybranches/5forwarders/exactterminal/wordstoresPASS.
51PITtestsPASS incl10ELF/disassembly/symbolnegativecontrols. Staticinventory/range
only,notliveness/dataflow/callbackidentity/physicalproof. NoHW/targetchange.
Next source/artifact-bound readonlycompositionauditgate/deploymentrefusal.
Evidence `evidence/pit-composition-flow-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-28 — composition fault/reentry qualification offline

49PITtestsPASS;actualCoptimized/sanitized54receiptinterruptions+2controls,
3metadatafailuresZEROreceiptwrites/barriers,7badplanstatespreserved/nocallbacks,
everycallbacknestedreentryrejected. Lifecycle/build/publicationoutcomesseparate.
NoHW/targetsourcechange. Next newtargetcompositionflow/mutationgate offline.
Evidence `evidence/pit-compose-faults-offline-2026-10-28`; DDR NOT_ADMITTED.

## 2026-10-27 — forwarding callback metadata integrated in audit target

48PITtestsPASS;realforwarding/builder/publisher6fakecasesbyteexactPython.
TargetfullLTOlink/layout/noUND/entry+5forwarderwordstorechecksPASS. Entry288+
maxforward44=332internalNOTtotalstack. MSRmetadataobserved;hashesEXTERNAL.
NoHW/hook/backend/newadmission/MUSTNOTDEPLOY. Next metadata/publicationfault
coupling+reentrynegative tests. Evidence `evidence/pit-forwarded-status-target-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — C validity-derived terminal metadata offline

47PITtestsPASS;realCbuilder computesMSRvalidityfromcalledmask/returncode and
derivesstatus;6CfakecasesstillbyteexactPython. Eightinvalidcontrolsleaveoutput
unchanged. HashesEXTERNAL/notcomputed/authenticated. MBstandalonelink/noUND/
wordstoresPASS/frame24NOTtotal. NoHW/fulltargetintegration. Next targetaudit
callbacklogging+builderintegration. Evidence `evidence/pit-c-validity-metadata-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — missing MSR callback observation controls offline

46PITtestsPASS;6actualCfakeeventcases->Python exactreceiptmatch:initialMSR/
disable/checked/finalMSRfail+IEunchanged =>UNPROVEN,controlCOMPLETE. Failedcallback
output ignored byvalidity;5forgedvaliditycontrols+poison/truncationPASS. NoHW/
targetchange. Next Cvalidity-to-recordmetadata builder. Evidence
`evidence/pit-missing-msr-observation-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — fake C event/receipt provenance crosscheck offline

45PITtestsPASS;5actualCfakecallbacktraces->Pythonproducer exact96Breceiptmatch,
14trace/imagecontrolsrejected. Cprecomputedfixedvectors independentlyhashed;
NOTtargethashproducer/authenticatedHW. Post-snapshotIRQdrift remains explicit
limit/sleepfalse. NoHW/targetchange. Next initial-observationfailuretraces.
Evidence `evidence/pit-c-event-provenance-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — observation-derived receipt model offline

44PITtestsPASS;stagedproducer deriveshashesfromimage/samplebytes andstatusfrom
suppliedobservations;nocallerdigest/terminalsuccessoverride. InitialIRQfailure
blocksamples/lateIRQforcesUNPROVEN. ActualELF+SYNTHETICtrace roundtrip labeled.
NOTauthenticatedHW/targethashproducer;physicalmetadatagapOPEN. NoHW/targetchange.
Next fakeCevents->producer crosscheck. Evidence `evidence/pit-receipt-provenance-model-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — target status composition audit and refusal fix

FullnewPMUlink/layout/noUND/wordstoresPASS;frame220NOTtotal. Status/publication
outcomesseparate;MSR/hashmetadata stillcaller-suppliedNOTderived/trusted.
Newentryv3refused;initialmissing-symbolKeyErrorchangedtocontrolledValueError,
regression+40PITtestsPASS. NoHW/hook/backend/MUSTNOTDEPLOY. Next observation-to-
receiptprovenancemodel. Evidence `evidence/pit-target-status-composition-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — lifecycle/status writer C composition offline

39PITtestsPASS inclCoptimized/sanitized5pairedresults->Python and54receipt
interruptions. LifecycleCOMPLETEcan coexistreceiptUNKNOWN;committedsamplesplus
errornotpromoted. LaterIRQchangeDURINGreceiptpublication remainsundetectable
fromearlierMSRbytes;explicitlimit/notcurrentIRQ/sleepproof. NoHW/targetsource
change. Next targetcomposition/stack/wordstoreaudit. Evidence
`evidence/pit-status-writer-coupling-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — C terminal-intent record publication offline

38PITtestsPASS inclCoptimized/sanitized108interruptions/Cbytes->Pythondecoder.
96Bassertionshost+MBPASS;word-onlypublishcopy,source mutation frozen. MBstandalone
noUND/no subwordstores/frame152excludingcallbacks. ProvidedhashesNOTcomputed/
authenticated;framingNOTsleep/hardwareproof. NoHW/noPMUintegration/MUSTNOTDEPLOY.
Next lifecycle-status/fakewriter coupling. Evidence `evidence/pit-terminal-c-record-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — separate terminal-intent receipt offline

37PITtestsPASS;96Bversionedterminaldecoder binds session/image/samplehash and
status. COMPLETErequiresIEclearMSRmatch+same-sessionvalidsamples. Errorsmay
coexistcommittedsamples;ALLsleep_proven=false/nohardwareproof. No targetwriter/
MMIO/hook/physicalparser/HW change. Next C layout/fakepublication interruption
tests. Evidence `evidence/pit-terminal-receipt-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — final-MSR-v3 target link requalification offline

ActualnewELF/layout/wordstore/scopedflow/sourcegatePASS:30branches10abstractcalls.
33PITtestsPASS inclmissingfinalMSR/compare/errortestmutants. Normal-resulttail
MSRcheckbeforeadapter;initialIRQerrorstillUNPROVEN. Notglobalsymbolicdominance/
liveness/callbackproof. Frame172+adapter4 exclude otherframes. NoHW/MUSTNOTDEPLOY.
Next separateversionedterminalstatusreceiptmodel;presleepwritenotsleepproof.
Evidence `evidence/pit-final-msr-link-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — post-callback MSR gap fixed in offline model

OldCregressionFAILreproduced:callbackcanchangeIRQafterinitialcheck. Newfinal
MSRread/exactmatchorIRQ_UNPROVEN;32PITtestsPASS incloptimized/sanitized4controls.
CommittedsamplesNOTterminal/sleepreceipt. MBmodelframe88NOTtotal;oldv2link/pins
STALE. StartupSP/BSSwordclearreviewconditional,no liveentryproof. NoHW.
Next changedtargetlink/finalMSRdominance+separateterminalreceipt tests.
Evidence `evidence/pit-post-callback-irq-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — word-v2 profile requalification offline

31PITtestsPASS/crossshaperejected. ActualnewELF27branches/9abstractcalls/one
memset/wordstore+layout/sourcegatePASS;newv2profile10sources7helpers. Conditional
SPalign4/frame164/offset28/len48 review;notlivecallback/libraryallpathproof.
NoHW/MUSTNOTDEPLOY;recovery/visibilityOPEN. Next callback/terminalcontext+
stack/initreview. Evidence `evidence/pit-word-v2-requalification-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — PMU RAM word-write correction and recovery feasibility

UG1085p113wordwritesonly:old separatelylinkedPITcopieshad sbi;fullinlinedprofile
alreadywordonly. Fixedvolatileu32copiesforbothcontexts;newfullELFsubwordcheck/
layoutPASS,30PITtestsPASS. Oldstandalonepublisherrejected. Oldpins/flowshapeSTALE.
Restoredebugdependent/noindependenthungreadrecoveryqualified. NoHW/MUSTNOTDEPLOY.
Next changedflow+alignedinitializationaudit. Evidence `evidence/pit-pmu-word-write-fix-offline-2026-10-27`.
DDR NOT_ADMITTED.

## 2026-10-27 — source/artifact-bound PIT offline audit gate

ActualfreshELF/layout/flow+10source/6helperpinsPASS;28PITtestsPASS incl19changed
inputcontrols. Unconditionaldeploymentrefusal;oldguardpreflightrejectsschema.
NoexecuteCLI/newphysicalhook/backend/mailbox/admission/HW. Hashesconsistency
only,nottrustedprovenance. Next image-specific adapter feasibility contract.
Evidence `evidence/pit-source-artifact-gate-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — linked PIT profile flow controls offline

ActualELFscopedflowPASS:24internalbranches/directtargetinventory/9abstractcalls,
exactterminal/adapter/no returns. 26PITtestsPASS incl6consistentELF+disassembly
mutations+staledisassemblynegative. NOTcallbackidentity/dataflow/liveness/IRQ
dominance/MMIOproof. NoHW/auditMUSTNOTDEPLOY. Next source/artifact-bound refusal
gate. Evidence `evidence/pit-profile-flow-controls-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — fresh complete PMU audit link without vector guard

Freshvendorobjects+newPITcomponents LTOlink/footprint/noUND PASS;oldguard
symbolsabsent,newterminal exact3opcodes. Entryframe164/adapter4 exclude callback/
caller/exceptions. Retained-only/no runtime hook/no physical callbacks/mailbox.
MUST NOT DEPLOY/noHW. Next machine linked-flow mutation checks.
Evidence `evidence/pmu-fresh-pit-audit-link-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — fresh standalone sleep terminal audit offline

24PITtestsPASS;actual new ELF exact mbar1/sleep/backbranch checkerPASS/frame0/
noUND. No historical vector/GPO0 code. EntryZERO standalone ELF MUST NOT DEPLOY.
Auditoptinabsent compile refusalPASS. No live sleep/visibility/IRQ/ROM proof/HW.
Next fresh complete non-vector PMU audit integration without MMIO backend.
Evidence `evidence/pit-terminal-flow-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — counter-before-sleep lifecycle design offline

22PITtestsPASS incl C optimized/sanitized15lifecycle scenarios. MSR check before
reads; incomplete read blocks writes; admitted returned paths hit terminal model
once. Returning model is NOT physical sleep. MBobject408/frame84,pit_captureUND;
no final profile ELF. Design-only source pins/addressnull/deployfalse. NoHW.
Next fresh GPO0-free guard generation/nonreturning linked audit offline.
Evidence `evidence/pit-counter-sleep-design-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — PIT RAM ownership and consumer path offline

21PITtestsPASS;new48B BSS layout probe ffddbe58 disjoint sized buffers/stack.
Not a physical slot reservation. Old helper addresses incompatible with this
link; never reuse. Host AP0 RAM access requires qualified PMU sleep lifecycle,
capture must precede sleep. No visibility/fault/recovery proof/HW. Audit ELF
MUST NOT DEPLOY. Next new GPO0-free counter/sleep profile design+symbol binding
offline. Evidence `evidence/pit-slot-ownership-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — actual BSP access/barrier probe offline

Six MB probe inventories PASS: In32=lwi,Out32=swi,DATA_SYNC=mbar1; both BSP and
explicit-clobber load pairs retain two loads. No compiler reordering bug shown.
No bus-error return/hang preemption/DAP visibility qualification. Physical
adapter NOT_READY; next slot ownership/lifetime+consumer path audit offline.
No HW. Evidence `evidence/pmu-bsp-access-review-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — C PIT collection/publication coupling offline

19PITtestsPASS incl optimized/sanitized8readfailures=>zero writes/barriers,
30publicationfailures/no retry. PMULTOlink/noUND PASS; inlined frame152 excludes
callbacks/caller/exceptions. No physical backend/HW; audit ELF MUST NOT DEPLOY.
Next concrete adapter access/fault/visibility source review; DDR NOT_ADMITTED.
Evidence `evidence/pit-capture-coupling-offline-2026-10-27`.

## 2026-10-27 — C PIT publisher and target link offline

18 PIT tests PASS incl C optimized/sanitized60interruptions/private source copy.
PMU LTO link/noUND PASS; frame104 excludes callback/caller. Two barrier callback
calls and final commit order reviewed, no physical barrier/visibility proof.
Audit ELF MUST NOT DEPLOY; no HW. Next C collector/publisher coupling failure
tests. Evidence `evidence/pit-c-publisher-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — PIT writer interruption model offline

17 PIT tests PASS, including60 failure cut points and buffered-payload/missing
barrier negative. Invalidate/barrier/payload/barrier/commit model; failure gives
VISIBILITY_UNKNOWN, never cancellation or retry. No physical barrier/backend/HW.
Next C publisher fake-callback tests/target order review; DDR NOT_ADMITTED.
Evidence `evidence/pit-writer-interruption-offline-2026-10-27`.

## 2026-10-27 — PIT publication receipt contract offline

13 PIT tests PASS; strict48-byte/two-snapshot decoder rejects all48 single-byte
changes, incomplete/stale-nonce/version/shape. C layout assertions host+MB PASS.
Equal samples do NOT exclude stale visibility/ABA; no barrier/HW admission added.
Next offline writer interruption/state-machine tests and visibility review.
Evidence `evidence/pit-publication-contract-offline-2026-10-27`; DDR NOT_ADMITTED.

## 2026-10-27 — PIT final target link review offline

PMU LTO link PASS/no undefined symbols; collector ABI/address/commit store
reviewed. Frame88,memset leaf/no frame; callback/caller total UNKNOWN. No mbar,
therefore single-context return-only contract, no cross-core publication proof.
Audit ELF contains historical prohibited guard and MUST NOT deploy. No HW.
Evidence `evidence/pit-final-link-offline-2026-10-27`. Next offline publication
adapter contract/negative tests; DDR NOT_ADMITTED.

## 2026-10-27 — C PIT collector offline

Actual C optimized+ASan/UBSan PASS; all eight failure positions preserve output,
no retry/reentrancy. Nine PIT tests PASS total. MicroBlaze object text548,frame88
(excludes callbacks/libraries), unresolved memset; no final link/target execution.
No HW/backend/deployment; DDR NOT_ADMITTED. Next final target link/ABI/publication
review. Evidence `evidence/pit-c-collector-offline-2026-10-27`.

## 2026-10-27 — one-shot PIT collection model offline

Eight tests PASS, including 40 failure variants; first error stops collection,
no partial record/retry/reentrancy. Eight calls do not bound a hung MMIO read.
PMU-local capture design recorded; no physical backend/HW/runtime change.
DDR NOT_ADMITTED. Evidence `evidence/pit-collection-contract-offline-2026-10-27`.
Next separate C collector fault tests and target review offline.

## 2026-10-27 — counter-only observation schema offline

Strict eight-sample RO counter decoder: four tests PASS, including WO address
rejection and rollover aliasing. Raw equality only; no elapsed ticks, frequency
or ownership inference. No capture backend/HW; DDR remains NOT_ADMITTED.
Evidence `evidence/pit-counter-schema-offline-2026-10-27`. Next bounded callback
contract and PMU-local capture design offline.

## 2026-10-27 — GPO0 write-only discovery invalidates mapping inference

UG1087GPO0/DEBUG_REMAP WO:earlierread0NOTROMselectionproof;mappingUNKNOWN.
Vector-v1deployment/builderblocked,directMicroBlazecompile#error;archivalparser
rawonly/UNKNOWN. Refusal/transporttestsPASS. Historicalrawbytes/successes/failures
preserved,incorrectnarrativesannotated. PITpreloadWO,counterRO,controlmixed:
newplan8PMUlocalcounter-onlyreads,no executableHW yet. NoHW;DDRNOT_ADMITTED.
Evidence `evidence/pmu-writeonly-correction-2026-10-27`.


## 2026-10-27 — real PMU timer/MMIO contract not ready

ActualBSP MBbusyloop/noTickTimer,compiledlibnoXTime_GetTime. SchedulerPIT1 reload
10ms/softwaretickIRQ,notguarddeadlinewithIEclear. VolatileIn/Out no ordinaryerror
status orhungaccesspreemption. ATBcoverage/enableforPMU->AIBnotproven. NoHW/writes.
PhysicalbackendNOT_READY;nextPITownership+accessrouteinventory/read-onlyplan,
DDRNOT_ADMITTED. Evidence `evidence/pmu-time-mmio-contract-2026-10-27`.


## 2026-10-27 — changed deadline ABI MicroBlaze/LTO audit PASS offline

Actualrecipe auditlink/localfootprintPASS. ElevennativeABIwords bindstart r7/r8,
timeout r9/r10/calleesavedpairs. Hostdeadline optimized+ASanUBSan18scenario variants
PASSinclhigh64bitbase/>32bittimeout. Finalwriteframe76(previous44);internalread/
writepaths248excludeexternalcost. NoHW/MMIO/deployment. Nexttimer/transportbounded
faultcontract;DDRNOT_ADMITTED. Evidence `evidence/aib-deadline-target-audit-2026-10-27`.


## 2026-10-27 — backend recheck deadline bug reproduced/fixed offline

Before100tickrecheck/10budgetstilldispatchedwrite;actualC reproduced. Newcallback
start/timeoutABI,backendentry+postrechecktimechecks blocklate dispatch. Transport
errorcodesmappedIOuncertain,notfalsecancellation. FourCoptimized/ASanUBSan suites
PASSincllatecompletion/no rollback. NoHW. Oldtargetauditstale;nextrebuildABI/
stack/linkbeforetransport/deployment. DDRNOT_ADMITTED. Evidence
`evidence/aib-deadline-fix-offline-2026-10-27`.


## 2026-10-27 — backend PMU LTO callback/address audit PASS offline

Exactlinkedcallbackstores/readenumtablePASS;actualELFmutationsrejected. Stack
internalread172+48+28=248excludestransport/caller. NoMMIO/deployment/HW. Newtime
obligation:backendREQ-TYPErechecksoccurafterprotocoldeadlinecheck,beforewrite;
no claim allpostdeadlinewritesprevented. Nexttimedfaultinjection/budgetcontract;
DDRNOT_ADMITTED. Evidence `evidence/aib-backend-link-offline-2026-10-27`.


## 2026-10-27 — fixed-address backend policy adapter offline PASS

REQ/TYPE/ACKreads mappedfixed;soleREQwrite preservesinitialUSBbits/selectedmask,
rechecksREQ-TYPE,oneattempt/no clear/retry. Actualadapter+session+protocoloptimized/
ASanUBSanfixturesPASS;session/corefixturesPASS. No physicalMMIO/backend/HW.
OCM/debug/restorationaccessunderisolation notproven;sourcehold/concurrentwriters
open. NextMicroBlazelink/callbacktable+boundedtransportaudit;DDRNOT_ADMITTED.
Evidence `evidence/aib-backend-policy-offline-2026-10-27`.


## 2026-10-27 — one-shot C session + isolated PMU LTO link PASS offline

Boot/nonce/sequencebind,consume-beforecallback,no retry/rearm;actualhostoptimized+
ASan/UBSan session/corefixturesPASS. Audit-onlyPMUlink+layoutPASS,no mainhook/MMIO
backend/deployment. Finalframesexecute172/snapshot48,notfullbound. Tokensnotphysical
bootproof,concurrentwritersunexcluded. NoHW. Nextboundedbackend/address/callback
contract+core/restorationaccessreview;DDRNOT_ADMITTED. Evidence
`evidence/aib-session-link-offline-2026-10-27`.


## 2026-10-27 — strict AIB actual MicroBlaze object build PASS offline

ReplayedactualPMUrecipe+nonLTOstacktwin;1264byte.text identical,data/bss0.
Staticframes116+48=164internalonly,notfinalbound. Compileradds36bytememset;
readelf/relocation exposeUNDdespitefatLTO-nmempty. Callbackaddresses/stackopen.
No finalfirmware/backend/HW. NextCsessionbinding thenisolatedlinkaudit;
DDRNOT_ADMITTED. Evidence `evidence/aib-strict-microblaze-2026-10-27`.


## 2026-10-27 — strict AIB callback protocol C offline PASS

NoMMIObackend/firmwareintegration. RPUmasksubsetonly,onepreservingrequestwrite,
fullACK/unchangedREQ-TYPE,finitepoll/deadline,callbackerrors/timeouts noautorelease.
ActualCoptimized+ASan/UBSanfixturesPASS;5PythonmodeltestsPASS. ResultneverDDRpermit;
callbackbounds/competingwriters/sessioncoverage unresolved. NoHW. NextMicroBlaze
objectcompile/stack-call audit+sessionbinding. Evidence
`evidence/aib-strict-c-offline-2026-10-27`.


## 2026-10-27 — retained AIB bits map to USB slave interfaces offline

REQ/ACK00c00000=USB0S/USB1S instances7/8 LPD->USB,notUSB-DMA-toDDR isolation.
14AXImapheadercrosscheck+2testsPASS;5ACKmodeltestsPASSinclrealUSBbaselinepreserve.
PMUSBtransitionpathfound,actualinitializerUNKNOWN. AMDspecialRPUreset permits
continue-after-timeout;notgeneralvendorbug,stillnotstrictdrainreceipt. NoHW.
NextisolatedCstrictRPUMACK/hold/mockbackend;DDRNOT_ADMITTED. Evidence
`evidence/aib-directed-map-2026-10-27`.


## 2026-10-27 — changed no-AIB guard-context recovery physical PASS

Onelease145.512s;guardPASS thenr0/download/resume7orderedstagesPASS. Fullnormal
TTL/CoreDMA/analyzer/MonInj/EthernetrestorePASS192.168.2.3. Reserves/leasereleased.
InitialpreHWstorageblock preserved,owncompletedbuildverifiedrelocation1380entries
oldpathsymlink;thresholdunchanged. No AIB/Si/SD/flash/OTP/Kasli changes.
PriorFAIL/rootcauseUNKNOWN unchanged;notAIBcausalproof. Nextofflineclassify
existingAIBinstance/initializationcoverage;DDRNOT_ADMITTED. Evidence
`evidence/guard-context-recovery-hardware-2026-10-27`.


## 2026-10-27 — restoration contexts compared; changed no-AIB guard plan

RetainedPASS/FAILsamePMU/PL/MSR/GPO0;extraAIBreads differ,butcausationUNKNOWN.
FreshplanexplicitnoAIB,newr0gate andshared7orderedstagevalidator. Fullpreflight+
16Tcl/wrapper/image/lifecycletestsPASS. NoHW;nextONEboundedchangedguardcontext
qualification,abortwithoutretryonfailure. Normalbaselineuntouched;DDRNOT_ADMITTED.
Evidence `evidence/pmu-restore-context-comparison-2026-10-27` and
`evidence/guard-context-recovery-plan-2026-10-27`.


## 2026-10-27 — normal-only r0-gated PMU restore physical PASS

OneGenesyslease80.475s;stop/halt/r0zero/download/resume7orderedmarkersPASS.
Fullnormalreset/boot/TTL/CoreDMA/analyzer/MonInj/EthernetPASS192.168.2.3.
Realreservesreleasedbeforeload/leasereleased. No guard/AIBwrite/Si/SD/flash/OTP/
Kasli. NormalcontextONLY,notguard-stateproof;oldFAIL/rootcauseUNKNOWN unchanged.
Nextofflineguardrecoveryobligationreview;DDRNOT_ADMITTED. Evidence
`evidence/pmu-restore-normal-hardware-2026-10-27`.


## 2026-10-27 — normal-only restoration qualification plan PASS offline

Newwrapper defaultsnoHW,exactnormalartifact/helperpins,sharedlease/realreserves.
One r0-gatedPMUbootstrap thennormalruntime/tests;7orderedmarkers,no retry/guard/
AIBwrites. Threewrapper+fourTcltestsPASS;offlineplanv2PASS. Nextboundednormal-only
physicalqualification,notguard-stateproof. Baselineunchanged;DDRNOT_ADMITTED.
Evidence `evidence/pmu-restore-qualification-plan-2026-10-27`.


## 2026-10-27 — pre-download PMU register gate prepared offline

Restorationloggap:stop/suspended followedbydow withoutcore-registerread. Added
exactr0zero-dict gatebeforeRAMdownload+stage markers;no retry/force. Installed
XSDBnvlist implementationreviewed. FourTclmock+sixlifecycle testsPASS;physical
newgateNOT_RUN/rootcauseUNKNOWN. Oldpinsinvalidated,historypreserved. Current
normalbaselineunchanged;DDRNOT_ADMITTED. Evidence
`evidence/pmu-restore-register-gate-2026-10-27`.


## 2026-10-27 — normal runtime recovered after user reboot PASS

OneGenesyslease87.214s;exactnormalartifactsverified,PMUdownload/FSBL/PL/CPUloadPASS.
TTL/CoreDMA/analyzer/MonInj/EthernetPASS192.168.2.3. Lease/reservesreleased.
No diagnosticguard/AIBwrite/Si/SD/flash/OTP/Kasli. PreviousrestoreFAILpreserved;
rootcauseUNKNOWN,notunchangedretryapproval. Currentbaselineusable;DDRNOT_ADMITTED.
Evidence `evidence/genesys-cold-recovery-2026-10-27`.


## 2026-10-24 — AIB readonly capture PASS; PMU restore download FAIL

PostguardREQ/ACK00c00000/TYPE19cf000f twice;selectedRPUMbits30000clear,notglobalzero.
OverallFAIL/restorationFAIL:positivePMUdebughalt thenbaselineELFdowffdc0000 error
MicroBlazedataregisterread. No normalreset/load/debug/Ethernet;currentbaseline
NOT_RESTORED/UNKNOWN. No unchangedretry/force/resetbypass. Lease released;board
requiresphysicalpowercycle thenleasednormalrecovery beforeotheruse. Storage
reservesworked;earlierpreHWspaceblock+verifiedownartifactrelocationpreserved.
DDRNOT_ADMITTED. Evidence `evidence/aib-after-guard-hardware-2026-10-24`.


## 2026-10-24 — parent-owned post-guard AIB observation integrated offline

Explicitbooleanrequiresguard/no-master;exactprobe/decoderpins passedtoinherited
leasechild. Eightreadsafterguard,nowrites,retryornewfirmware. Fullpreflight+
11integration/transport/dispatch/lifecycletestsPASS. Freshmanifests preservehistory.
NoHW. Nextboundedchangedobservation+reservedrestoration;DDRNOT_ADMITTED. Evidence
`evidence/aib-guard-integration-2026-10-24`.


## 2026-10-24 — fixed AIB readonly schema/decoder PASS offline

TwoREQ/TYPE/ACK/REQsamples,8fixedAP0reads,no writes/reset/force. ActualTclmock+
strictdecoder2testsPASS;changed/malformed/ownedstateshandled,no writepermit.
ABA/nonatomicsnapshot/ownershiplimitations explicit. NoHW/standalonelauncher.
Nextoptionalparentownedobserverintegration/freshpins;DDRNOT_ADMITTED. Evidence
`evidence/aib-readonly-offline-2026-10-24`.


## 2026-10-24 — explicit AIB ACK/hold reference model PASS offline

RPUmaster-onlymask30000;freshREQ/ACK,boot/sequence/type/requestchecks,finitepolls,
allbitsACK required. Partial/timeout=>FAILED_HELD,noautorelease;successstillnotDDR
permit. Fourmodeltests+vendorbodytestPASS. OCM/LPDDDRothermasks rejected;control
access/ownershipcoverageunproven. NoHW/MMIO/firmwareintegration. Nextfixedreadonly
REQ/ACK/TYPEschema+decoder;DDRNOT_ADMITTED. Evidence
`evidence/aib-ack-protocol-offline-2026-10-24`.


## 2026-10-24 — documented AIB drain found; vendor timeout is not propagated

UG1085p420 AIB blocksnew/completespostedtransactions withACK. ExactRPU sleep
callsvoidXPfw_AibEnable thenreset/NCPUHALT anddisablesisolation;returnsSUCCESS.
Actualvendorfunction hostmockPASS:missingACK15pollsreturnsnormally,immediateACK
1poll. ThusRPU successNOTdrainreceipt. NoHW/firmwarechange. NextdiagnosticACK
protocol+pathcoverage/controlaccessreview beforeanyisolationcandidate;DDRNOT_ADMITTED.
Evidence `evidence/pmu-rpu-aib-review-2026-10-24`.


## 2026-10-24 — reset/release semantics narrowed offline

UG1085:APUreset notgracefulrequesttermination;PMUSRST preservesstate unlikePOR.
ExactFSBLJTAGbranch bypassesordinarypartitionload,setsRPUusagebits(policyonly).
No inference that ordinarycore-releasebranchesran. Threeobligations separated:
currentexecution/futurerelease/priortransactiondrain. NoHW/resetchanges.
NextPMURPUsleep/wake/reset transitions+interconnectresetguarantees;DDRNOT_ADMITTED.
Evidence `evidence/ddr-reset-release-review-2026-10-24`.


## 2026-10-24 — core/history ordering gap and observe-dispatch fix offline

Master/core snapshots precede PMUguard;no-masterPL suppressesnewrequests only,
notearlierPSdrain/globalepoch. No newHWcapture selected. Nextresetdomain/FSBL
release audit. Fixed observe-onlybranch accidentallyusingguardprofileargs;actual
ASTbranchPASSguardNone,priorbugnegativecontrolrejected. LastHWguard unaffected.
Changedhelperhash invalidatesolddeploymanifests;no repinninghistoricalproofs.
DDRNOT_ADMITTED. Evidence `evidence/ddr-core-history-review-2026-10-24`.


## 2026-10-24 — physical PMU-local GPO0 snapshot PASS, normal restored

Singlelease147.988s. Version1/rawGPO0=0 captured once byPMU, fourcoherentrecord
reads;bit0clear=>defaultROMvectors atsample. No remapwrite/ROMread/privatealias.
ACK0/IEcheckPASS. ExplicitPMUbootstrap/fullnormalTTL/CoreDMA/analyzer/MonInj/
EthernetrestorePASS192.168.2.3;twoFS768MiBreservesreleased/leasefree. NoSi/SD/
flash/OTP/Kasli. ROMeventbehavior/futuremap stillopen;DDRNOT_ADMITTED. Nextoffline
independentcore/historyexclusion, no unchangedrepeat. Evidence
`evidence/pmu-vector-snapshot-hardware-2026-10-24`.


## 2026-10-24 — vector-v1 read-address/parser/integration gates PASS offline

Strict singleGPO0read+version/store checks;newliteraladdress transport and parser
rejectlegacy/mismatched/unstable records. Nineguardtests+fullparentpreflightPASS.
Freshnestedmanifests preservehistoricproofs. NoHW. Nextboundedleasedsnapshot+
reservednormalrestoration;bit0samplewillnotadmitDDR. Evidence
`evidence/pmu-vector-snapshot-integration-2026-10-24`.


## 2026-10-24 — opt-in PMU-local GPO0 snapshot built offline

--vector-snapshot requires labguard;localreadonlyXil_In32 GPO0,version1/rawfield
in reservedrecordwords,ACK0/sleep preserved. ActualELF layout/guardPASS;read
ffdc4738 fromffd40010,terminalffdc474c. C host good/badMSR with/withoutflagPASS.
NoHW;oldparser/layoutpinsrejectnewformat. Next strictreadmutationchecker and
versionedtransport/freshgates;DDRNOT_ADMITTED. Evidence
`evidence/pmu-vector-snapshot-offline-2026-10-24`.


## 2026-10-24 — vector mapping depends on uncaptured GPO0 remap

UG1085p119 and exactheader define GPO0bit0 ROM/RAM64bytevector remap. Thus prior
baseaddress alone does NOT establish liveROMentry; mappingUNKNOWN. ROMextension
table mechanism found but not general exception/break forwarding proof. NoHW or
remapwrites. Next linkedstartup/BSP audit then bounded PMUlocal readonlytelemetry
plan ifneeded;DDRNOT_ADMITTED. Evidence `evidence/pmu-vector-remap-review-2026-10-24`.


## 2026-10-24 — ROM/RAM vector bridge identified as open boundary

BSP basevectorsffd00000 lies in PMUROM; auditedELF vectors are RAMffdc0000.
RAMbreakslotffdc0018 has8zero filebytes/no handlersection. Prior handler/stack
review is conditional on unproved ROM->RAM eventbridge, not fullhardwarepath.
Physicalguard/restorePASSunchanged. NoHW/ROMreads/firmwarechanges. Nextmaintained
AMDROM/eventforwardingAPI source review;DDRNOT_ADMITTED. Evidence
`evidence/pmu-rom-vector-boundary-2026-10-24`.


## 2026-10-24 — ordinary PMU guard stack chain identified offline

ExactELF Init->Main->guard;CoreLoop/telemetry inlined. Retained64+28=92bytes,
conditionalSPffddd504. Prior276frameinventory+92=368 is NOT runtime bound.
Hardwareexception clearsEE/setsEIP perAMD;reset/nonmaskablebreak and actualcore
faultconfiguration unresolved. No HW/firmwarechanges;DDRNOT_ADMITTED. Next linked
breakvector/coreconfiguration/ROM review. Evidence
`evidence/pmu-guard-stack-entry-2026-10-24`.


## 2026-10-24 — exact exception format/varargs/frame inventory offline

ELF format contains four%x integer fields, no%s/dynamic pointer formatting.
Four handler register arguments match linked printf spill/varargs offsets inside
28byte callerframe. Ctype257bytes localPMU. Six negative frame adjustments sum276
but are NOT runtime stack bound; entrySP/nesting/priorframes remain unresolved.
No HW/firmwarechange;DDR NOT_ADMITTED. Next ordinaryguard-entry stack chain and
exception-entry/nesting review. Evidence `evidence/pmu-format-stack-2026-10-24`.


## 2026-10-24 — printf range/direct exception MMIO review offline

CMPU/BLTID source semantics narrow surviving index to0..21 under prior CFG/callee
assumptions;10boundary arithmetic controls PASS. Direct errorMMIO/UART addresses
classified, notDDR; UARTpoll forward progress unbounded. Full format/ctype/varargs/
stack/helper footprint remains open. No HW/firmwarechanges;DDR NOT_ADMITTED.
Next exact format/ctype/varargs and exception-stack audit. Evidence
`evidence/pmu-printf-range-memory-2026-10-24`.


## 2026-10-24 — printf delay-slot structural dominance PASS offline

All printf instruction words bound to ELF. Contextual delay-slot graph shows
index-check instructions dominate indirect jump, assuming callees return normally.
Two tests PASS incl synthetic bypass/text mismatch rejection. Register-value/CMPU
semantics, callee ABI and memory footprint remain unresolved; DDR NOT_ADMITTED.
No HW/firmware changes. Evidence `evidence/pmu-printf-cfg-2026-10-24`.


## 2026-10-24 — printf indirect table bound to exact ELF offline

22table words atffdd35d0 resolve to7aligned targets inside xil_printf;9instruction
words pinned. Two actual-ELF tests PASS with corrupt-target/opcode controls.
Index-bound domination remains unproven; table inventory is not whole-path proof.
No HW/firmware changes; DDR NOT_ADMITTED. Next linked CFG bound/delay-slot review,
then memory footprint. Evidence `evidence/pmu-printf-table-2026-10-24`.


## 2026-10-24 — linked PMU exception inventory, exclusion still open

Offline exact-image direct-edge audit:13function blocks/26edges/148memoryops,
software/hardware exception selfloops verified. printf bra r3 atffdcc9ec remains
unresolved; conditional/unsupported control retained, effective addresses unproven.
Two decoder tests PASS. No HW or exception-policy changes. Next ELF-backed printf
jump-table and memory-footprint review; DDR NOT_ADMITTED. Evidence
`evidence/pmu-exception-flow-2026-10-24`.


## 2026-10-24 — post-guard exclusion obligations audited offline

Updated authoritative DDR admission status after physical sleep-guard PASS.
Seven whole-system obligations remain qualified/unclosed. Exact candidate source
shows preserved EE can reach hardware/software exception diagnostics/MMIO and
non-sleep loops; ordinary guard flow alone is insufficient. No HW access.
Next exact linked exception-vector/helper/transitive footprint audit, preserving
exception reporting. No unchanged capture retry; DDR NOT_ADMITTED. Evidence
`evidence/ddr-post-guard-review-2026-10-24`.


## 2026-10-23 — physical sleep guard capture and restoration PASS

Single Genesys lease143.994s, changed sleep image7a82b8f2...f51c4. Four coherent
nonce-bound records: MSR80000106->80000104, IEonly cleared; state2/ACK0/unresolved7f.
No timeout/retry. Explicit PMUdebug bootstrap and normal reset/load/TTL/CoreDMA/
analyzerwrap/MonInj/Ethernet restorationPASS192.168.2.3. TwoFS768MiB reserves
released before restore; lease released. No Si/SD/flash/OTP/Kasli changes.
Sampled record is not continuous PC/sleep/ROM-NMI/all-core exclusion proof;
full DDR NOT_ADMITTED. Next offline remaining exclusion obligations, no unchanged
repeat. Evidence `evidence/pmu-sleep-guard-hardware-2026-10-23`.


## 2026-10-23 — fresh sleep guard integration preflight PASS offline

Exact sleep terminal/image gate and fresh nested manifests prepared; historical
manifests preserved/rejected. Full parent preflight PASS. Eight guard tests PASS,
including first record-read timeout unwind without retry/alias. No HW access.
Next bounded leased capture with storage reserves and explicit PMU restoration;
wake residency and coherent live record remain unproven. DDR NOT_ADMITTED.
Evidence `evidence/pmu-sleep-guard-integration-2026-10-23`.


## 2026-10-23 — sleep guard compiled and qualified offline

Fresh enabled/default-disabled PMU builds PASS. Guard now publishes with barrier,
then sleep at0xffdc4738/backbranch; wakeup re-enters sleep without scheduler.
Linked checker rejects former nop loop, missing barrier, helper mutation/escape.
Three host/static test cases PASS; no physical sleep or DDR admission claim.
Old artifacts/manifests preserved. Existing hardware gate rejects changed terminal;
fresh sleep-specific manifest/gate and wake residency review are next. No HW access.
Evidence `evidence/pmu-sleep-guard-offline-2026-10-23`.


## 2026-10-23 — PMU RAM arbitration requirement identified offline

Official UG1085 v2.5 p113 requires sleeping PMU for external APB RAM access;
tight instruction fetch can starve external access. Failed guard ends in nop/
backward branch, so its no-load/store property was insufficient. This is a
documented test-design defect consistent with timeout, not proof of guard entry.
UG984 sleep/wakeup semantics and installed BSP reviewed. No HW or image changes.
Next: specifically changed default-off sleep terminal, linked-flow negative
controls and fresh pins before any bounded leased trial. ACK remains0; full DDR
NOT_ADMITTED. Evidence `evidence/pmu-guard-ram-review-2026-10-23`.



## 2026-10-23 — PMU lab-guard attempt FAIL; reserved-space/debug recovery PASS

Integrated explicit guard image gate and separate no-master trained child mode.
Parent restoration for this mode first positively halts exact PMU via debugger,
downloads/resumes original pinned PMU, then normal full reset/boot/debug/Ethernet;
missing bootstrap marker rejects recovery. Real block reserve held before target
access/released before restore. Sixteen offline gate/reserve/lifecycle controls
PASS. Fresh pins `evidence/pmu-guard-boot-integration-2026-10-23`. Enough room
obtained by relocating own completed2026-10-17 Kasli result:1334files862500246B
SHAverified, absolute/internal symlinks checked, old path preserved. No KasliHW.

Single physical cycle143.959s under Genesys lease: requestkind2 published, FIRST
guard-recordAP0readffdd7f68 failed APtransactiontimeout. No guard/MSR record, so
entry/IEclear NOT_PROVEN. No retry/force/alias/alternative-address read. Whole
candidateFAIL preserved. Exact PMUdebug halt/download/resume bootstrapPASS;
normal192.168.2.3 restored TTL/CoreDMA/analyzerwrap/MonInj/EthernetPASS. Two
filesystems768MiB real block reservations allocated/released; no storage failure.
Lease released. Evidence/rawbytehashes
`evidence/pmu-guard-boot-hardware-2026-10-23`. No Si/SD/flash/OTP/Kasli changes.

CauseUNDETERMINED: tight RAM instruction-fetch arbitration or interrupt-related
access dependencies are only hypotheses, not board fault diagnosis. Next offline
review PMU RAM/debug/arbitration and linked terminal before a specifically changed
candidate. No unchanged guard retry, no treating timeout as successful quiescence.
Full DDR NOT_RUN/NOT_ADMITTED; normal baseline restored and usable.


## 2026-10-23 — Guard image/request gates and explicit recovery Tcl (offline)

New exact guard gate reruns local layout/flow checks and regenerates nm/objdump
from selected ELF, comparing symbol/disassembly files. Fixed requestffdd7f20/
guardffdd7f68,64B record, terminalffdc4734; no reuse old addresses. Kind2 request
publisher checks fresh BSS, writes9bounded words only request32B, readback before
commit. Four fixed16word record attempts; requires exact session/state2/IE1->0
with all other MSR bits preserved/ACK0/unresolved7f, malformed/failure rejects.
No targetPC/continuous-state or ROM exclusion inferred from record.

Recovery must NOT depend on parked PMU servicing ordinary reset. Added exact
MicroBlaze PMU debugger selection, explicit stop and bounded positive halt check,
baseline download/resume BEFORE normal system reset/PMU-FSBL/ARTIQ restore.
Unconfirmed halt never downloads; bootstrap marker is not restoration PASS.
Four actual-Tcl/real-ELF/negative controls PASS; evidence
`evidence/pmu-guard-gates-offline-2026-10-23`. No new-image load/guard entry or
PMU stop on hardware. Next integrate this recovery step and guard capture in
parent lifecycle under shared lease with real block reserve/fresh pins; enough
space must precede any trial. Full DDR NOT_RUN/NOT_ADMITTED; normal baseline
unchanged. ROM/NMI/error/history/core requirements remain unresolved.


## 2026-10-23 — Default-disabled lab guard compiled/flow checked (offline)

Added explicit --lab-guard firmware variant; normal build has no guard function/
record and kind2 remains rejected. Opt-in validated requestkind2 uses maintained
interrupt-only helper, reads MSR before/after, reports state2 only for exact IE
clear with other bits preserved (otherwise state3). Both commit ACK0/unresolved7f
and enter no-return nop/backward-branch loop, no scheduler/sleep/resume dispatch.
New64B recordPMU-localffdd7f68, terminalffdc4734. Static checker binds actual
relative helper-call target, local layout, complete instructions, no return or
external conditional branch and pure terminal loop. Four controls PASS: actual C
host-child guard/failed-MSR, actual linked flow corruption rejection, no guard in
default ELF, and default requestkind2 rejection. Both full MicroBlaze builds link.
Evidence `evidence/pmu-lab-guard-offline-2026-10-23`; no target execution.

No HW/interrupt-mask/firmware change on board; normal ARTIQ unchanged. This is a
laboratory stop-loop candidate, NOT exclusive DDR ownership: exception/ROM/NMI/
error paths, prior transactions and secondary cores remain unqualified. Next
explicit image/layout/terminal observation gates and reserved-space restoration
preflight before considering one bounded guard entry/recovery trial. Old request
addresses/manifests must not be reused. Full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Fresh reserve-aware preflight and maintained IRQ-mask review

Regenerated complete nested helper pins against new allocated-reserve parent;
actual offline parent preflight PASS in
`evidence/restore-guarded-request-preflight-2026-10-23`. No unchanged request
execution. Offline sharedSSD checkpoint969580544bytes is BELOW1342177280
(reserve768MiB+normal512MiB), so hardware would not be admitted. Space must be
rechecked/reserved before next load; no threshold reduction or override.

Compiled maintained MicroBlaze interrupt/exception disable assembly using actual
BSP includes. Objects show IE-only clear0x2 versus EE clear0x100 via fallback
mfs/andi/mts. Canonical XPAR_MICROBLAZE_USE_MSR_INSTR is not assumed present;
no incorrect msrclr claim. Source Xil_ExceptionDisable conditionally calls both
helpers, so future laboratory guard should preserve exception diagnostics using
interrupt-only helper and explicit MSR readback. Actual object/mask/flow controls
PASS; `evidence/pmu-irq-policy-2026-10-23` contains commands/source/object hashes
and disassembly. No linked guard or target execution. IE0 is not ROM/NMI/error/
DDR exclusion; scheduler/history/secondary-core obligations remain.
Next isolated, default-disabled laboratory guard source design at qualified
boundary with no return to scheduler/no resume, ACK0 until remaining ownership
is established. Review whole control flow before any target attempt. No hardware
access; normal baseline unchanged; full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Allocated restoration reserve integrated/tested offline

Parent now allocates768MiB real blocks on each distinct runtime filesystem under
board lease BEFORE candidate access. posix_fallocate+fsync+st_blocks check;
files immediately unlinked, FDs parent-only (not inherited by children), so no
orphan reserve paths after process exit. Requires reserve+existing512MiB headroom,
then reruns unchanged storage admission. Deduplicates same-filesystem roles.
Lifecycle releases blocks BEFORE restoration after success/error/interrupt;
release failure recordsFAIL but still attempts restore. Context cleans partial
allocation/preflight failures. Results record allocation/release metadata.

Seventeen allocation/lifecycle/storage controls PASS, including parent refuses
before HW subprocess, actual blocks/no visible file, partial allocation cleanup,
KeyboardInterrupt, and release-error recovery. Actual default768MiB allocation/
release on root filesystem verified. No board access/HW-cycle claim. Evidence
`evidence/restore-reservation-offline-2026-10-23`. Does not guarantee against other
writers consuming space AFTER release, inode/quota/I/O faults or SIGKILL during
restore. No storage gate lowered/bypassed. Old helper-pinned manifests remain
historical and require fresh reviewed pins for future stages.
Next offline enough-space inventory and fresh guarded integration preflight,
then resume PMU IRQ/ROM exclusion work, not unchanged request replay. Normal
ARTIQ remains restored192.168.2.3; full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — PMU session echo PASS; storage blocked restore; separate recovery PASS

Integrated separate request-image gate into no-master trained boot. Exact symbol/
ELF/helper pins, kind1 only, fresh-zero request/echo records required. Fixed9word
writes only to request32B: invalidate generation, payload, full readback then
publishgeneration2/readback. Four fixed response snapshots bind nonce64/seq1/
statusOBSERVED/ACK0/reserved0. Six transport/observer controls PASS. Fresh nested
manifest `evidence/pmu-request-boot-integration-2026-10-23`.

Physical request/echo PASS, all4snapshots match nonce2afa586f3b265f9b/seq1.
PMU did NOT park/quiesce; no DDR backend. Automatic restoration then FAILED
before reset: concurrent disk consumption dropped sharedSSD from579735552 to
514957312bytes, below536870912minimum. Original FAIL/restorationFAIL retained,
not relabeled fullcyclePASS. Did not repeat candidate/request. Reacquired shared
Genesys lease for recovery; own completed2026-10-05 abi-suite copied/SHAverified
and replaced by preserved-path symlink on rootstate disk. Recovery77.18s then
restored originalPMU/ARTIQ192.168.2.3; physicalTTL/CoreDMA/analyzerwrap/MonInj/
EthernetPASS. Both leases released. Exact recovery script/logs/relocation and
assessment `evidence/pmu-request-boot-hardware-2026-10-23`.

No Si/SD/flash/OTP/Kasli changes. Next offline disk reservation/recovery guard
before more diagnostic loads: point-in-time headroom insufficient under concurrent
writers. Then progress IRQ/ROM exclusion policy; no unchanged request retry or
quiescence inference. Full DDR NOT_RUN/NOT_ADMITTED; normal baseline restored.


## 2026-10-23 — Session request/echo command compiled, observation-only (offline)

Added PMU-local request/echo32B records. Only kind1 OBSERVE accepted; nonce64,
monotonic sequence64, nonzero even generation, zero reserved, XOR corruption
check and repeated generation read. Publication clears echo generation first,
writes payload/statusOBSERVED/ACK0 then commits generation after mbar1. Four
mbar1 instructions verified in actual linked MicroBlaze disassembly. No park,
interrupt mask, resume or quiescence command. Three actual-C/source controls PASS:
partial publication, stale generation/sequence, bad checksum and kind2 rejected;
valid echo cannot assert ACK. Cooperative publication protocol, not authentication
or protection from malicious concurrent writers; no hardware transport exercised.

Fresh full firmware links; local-layout checkerPASS, telemetry nowffdd7e40,
requestffdd7e20/echoffdd7df4;8896bytes before table. Old hardcoded telemetry gate
rejects changed address and must not be reused. ELF8ae05823...810d9. IRQ/exception/
ECC/power source review retains unresolved exclusions. Evidence
`evidence/pmu-request-offline-2026-10-23`. No firmware/HW writes,baseline unchanged.
Next explicit new-image/symbol-derived fixed request publication/readback gate,
then bounded observational echo/mandatory restore test; no IRQ/ROM exclusion or
DDR admission inferred. Full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Diagnostic PMU boot/live boundary RAM telemetry PASS/restored

Optional PMU image override explicitly pinned/layout checked within normal
trained-observer/no-master window, excluding model stage. Existing normal
candidate/restore PMU pins unchanged. Dedicated fixed budget4samples: sequence,
8word burst, sequence; parser retains torn samples, accepts only equal-even
sequence plus magic/version/ACK0/unresolved7f/reserved0/nonzero count. Seven
capture/observer controls PASS. Fresh nested manifest
`evidence/pmu-boundary-boot-integration-2026-10-23`.

Physical cycle138.659s under shared Genesys lease PASS. Diagnostic PMUELF
286fb256...46e56b1 booted with trainedFSBL; two samples match sequence rule,
loopcounts5412/5415. Two concurrent/torn samples5418/5421 explicitly rejected,
no extra retries. This shows live boundary observation, not exclusion/coherence
proof under all reorder/wrap scenarios; PMU remains running, ACK0/unresolved7f.
No private register access, stop/mask/quiesce or physical DDR backend.
Normal PMU/ARTIQ restored192.168.2.3 TTL/CoreDMA/analyzerwrap/MonInj/EthernetPASS;
lease released. No Si/SD/flash/OTP/Kasli changes. Raw byte hashes and restoration:
`evidence/pmu-boundary-boot-hardware-2026-10-23`.

Next offline exact-session request channel/ordering and IRQ/ROM exclusion design
at qualified boundary before any ACK/park implementation; no unchanged telemetry
run. Full DDR NOT_RUN/NOT_ADMITTED; telemetry is not a write-test permit.


## 2026-10-23 — Documented external PMU RAM read physical PASS

Reviewed AMDUG1085 PMU view: local register file is PMU-only, while PMU RAM/
global registers have external32-bitAXI slave. This distinguishes failed private
AP0addressffd40024 from documented RAMffdc0000..ffddffff; no alias guessing or
private-register retry. XSDB2025.2 local mrd help confirms MEM-AP route. Dedicated
fixed allowlist two readsffdc0050, source-Tcl controls PASS, matching current
normal restore PMU ELF243e7751...eb31e (not diagnostic9f5c58 image).
Under shared Genesys lease two AP0read valuesb000ffdd match immutable code word.
No CPUtarget memory read/stop/reset/force/controlwrite or firmwareload. Raw logs/
source/reference hashes `evidence/pmu-ram-transport-2026-10-23`; lease released.

This closes access to this RAM code word only, not telemetry coherence or PMU
quiescence. Normal runtime not changed; no new network regression claimed.
Next integrate diagnostic PMU ELF with existing trained-boot/mandatory-restore
flow and fixed RAM record capture with sequence/readback validation. No generic
memorydump/privateMMIO probe; full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Full diagnostic PMU telemetry firmware linked (offline)

Replayed actual existing AMD compile/link recipe in fresh isolated application
copy, adding only telemetry define; existing BSP/libraries/PM boot services
retained. All application units rebuilt, full ELF links. Local layout checker:
MicroBlazeentryffdc0050, telemetry32B zero-init RAMffdd7cf4, stackffddc2bc..
ffddd2c0,9248bytes before extension table. Total sections120440bytes. LegacyRWE
segment flags preserved/reported. Two actual-image controls PASS, including
corrupt-size and DDR-segment rejection. Source/recipe/BSP hashes and link/layout/
size reports `evidence/pmu-boundary-link-2026-10-23`. ELF286fb256...46e56b1;
no hardware/boot/telemetry access/coherence/quiescence claim. ACK always0.

Next review PMU debug-target read-only address-space access without halting,
resetting or retrying failed AP0privateaddress; telemetry transport remains
unqualified. Only after explicit new-image boot/restore integration and read
qualification consider one diagnostic cycle. Full DDR NOT_RUN/NOT_ADMITTED;
normal runtime unchanged. No firmware/Si/SD/flash/OTP/Kasli writes.


## 2026-10-23 — Isolated AMD PMU boundary telemetry objects compile (offline)

Fresh source copy preserves original AMD PMU application. Exact-anchor patch
adds optional ARTIQ_PMU_BOUNDARY_TELEMETRY call at core-loop boundary before
sleep/scheduler. Header keeps32B static PMU-local BSS observation record;
ack always0/unresolved7f, no transport/host address or interrupt/service changes.
Actual patched AMD core compiles enabled/disabled with MicroBlazeGCC13.3/-Werror;
record symbol32B BSS only when enabled. Two controls PASS: actual C observations
cannot ACK even after counterwrap/forged field; changed/duplicate hook rejected.
Evidence `evidence/pmu-boundary-offline-2026-10-23`; original source hash retained.
No linked firmware/deployment/HW access or quiescence claim. Next isolated full
PMU link with unchanged AMD BSP/boot services, inspect local-memory capacity/
placement, and select a proven non-disruptive telemetry route. No private AP0
retry/alias guessing. Normal baseline unchanged; DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — PMU post-handoff protocol rules modeled (offline)

Defined boot/sequence-bound request->quiescence acknowledgment, only outside an
active handler at a reviewed AMD core-loop boundary. Seven explicit obligations
include scheduler/interrupt/core-release/PMU-memory exclusion and history drain;
these remain evidence requirements, not trusted host claims. No automatic resume
on timeout/disconnect after ACK: full PS restoration required. Four tests PASS,
including all128condition combinations, stale epoch/sequence, malformed fields/
clock rollback and timeout semantics. Receipts explicitly OFFLINE, never DDRpermit.
Transport/mailbox/IPI command UNSELECTED: model ELF RW extent spans linker gap
throughfffe4000; a mailbox placed there could be cleared by download. No private
PMU AP0 retry/alias or device reads. Design `diagnostics/ddr/PMU_QUIESCE_PROTOCOL.md`,
evidence `evidence/pmu-quiesce-protocol-offline-2026-10-23`.
No runtime firmware/board change. Next isolated AMD module/hook/transport source
integration and footprint/ROM-NMI/error review, before any deployment. Full DDR
NOT_RUN/NOT_ADMITTED; unresolved obligations cannot be bypassed by a model ACK.


## 2026-10-23 — Actual target PMU configuration profiles reviewed offline

Used installed MicroBlaze GCC13.3 target preprocessor withSDT/PSU_PMU and actual
BSP headers, preserving firmware sources. Baseline enables PM, scheduler, FPGA
load/readback and secure services. ENABLE_PM_VAL0 removes PM but leaves the
other service macros. Broader explicit service-reduced profile removes those
four top-level facilities; remaining subfeature macros are NOT proof services
are compiled/active or PMU dormant. SLEEP_WHEN_IDLE persists in all profiles.
Actual-header profile assertions and fresh-output rejection PASS. Inputs/macros/
hashes in `evidence/pmu-profiles-review-2026-10-23`.

FSBL source anchors show conditional XFsbl_PmInit->XPm_InitXilpm/
XPm_SetConfiguration path with error exit, so do not install no-PM as a drop-in
replacement in existing trained boot. This review builds no firmware and grants
no PMU stop/mask/DDR admission. Next prefer boot-compatible post-handoff PMU
quiescence/telemetry acknowledgment design, or a matched dedicated boot profile;
retain AMD platform code. No hardware access, normal runtime unchanged. Full
DDR NOT_RUN/NOT_ADMITTED; core/history exclusion remains explicit.


## 2026-10-23 — OCM model deliberate BRK physical capture PASS/restored

Added separately selected OCM_MODEL_BRK build: same layout, BRK#0x53 replaces
model call atfffc8880 after BSS initialization, before callbacks. Preflight
checks actual opcode d4200a60 for BRK mode and BL opcode class for normal mode;
BRK image cannot masquerade as normal. Decoder requires exact faultterminal/
vector4/EL3/ESRf2000053/ELRfffc8880/PSTATE/DAIF and zero report, distinct expected
fault status. Four offline loader/mode/negative controls PASS; fresh pins in
`evidence/ddr-model-brk-integration-2026-10-23`.

Physical cycle135.411s under shared Genesys lease PASS: exact deliberate
synchronous BRK captured, callbacks not reached. This does not qualify data abort,
SError or an unresponsive AXI transaction. Normal192.168.2.3 restored physical
TTL/CoreDMA/analyzerwrap/MonInj/EthernetPASS; lease released. No physical DDR
backend/DDRwrites,Si/SD/flash/OTP/Kaslichanges. Evidence/raw byte hashes:
`evidence/ddr-model-brk-hardware-2026-10-23`.
Next offline close explicit PMU/core/history ownership policy and define a bounded
physical-memory backend only once admission is justified. Do not repeat unchanged
model/BRK run; full DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — OCM model executes physically on A53; restore PASS

Integrated optional model stage AFTER trained OCM observer/no-master PL and
same-boot necessary master/peripheral checks. Parent requires no-master window,
exact nested ELF/layout/helper pins, reruns before/under shared lease. Child
selects exact CPU0 and requires halted predecessor terminal; captures fixed OCM
report. Seven offline loader/observer controls PASS. Fresh complete manifest
`evidence/ddr-model-boot-integration-2026-10-23`.

Initial attempt rejected by storage gate BEFORE hardware (<512MiB on sharedSSD).
Own completed2026-10-05 abi-acceptance build moved to root state disk:1578files/
551043483bytes SHA-verified plus symlink targets before old location replaced by
symlink. No tools/installers/other-thread files removed; relocation receipt kept.
Then physical cycle137.22s under shared Genesys lease PASS. Actual A53 reaches
model_done0xfffc888c/x15=0x33/x0=0; OCM report16writes/16reads/phase3/error0,
exact final address/tag/data matches, model_result0. These are OCM MODEL cells,
not physical DDR transactions. No injected exception/SError proof in this run.
Normal runtime restored192.168.2.3 TTL/CoreDMA/analyzerwrap/MonInj/EthernetPASS;
lease released. Evidence `evidence/ddr-model-boot-hardware-2026-10-23`.

No Si/SD/flash/OTP/Kasli writes. Full DDR NOT_RUN/NOT_ADMITTED. Next offline
model exception-injection qualification and explicit PMU/core/history ownership
policy before any physical DDR backend; no repeated unchanged model success run.


## 2026-10-23 — OCM model loader/report gate tested (offline)

Added library loader for exact positively halted predecessor observer terminal,
EL3/noMCI/DIF/CPU0 admission, checked download controls, VBAR readback, bounded
100ms run then confirmed halt. Fixed13word reads only model report/result inOCM;
no physical DDR addresses accessed by capture. Gate pins ELF/symbols/helpers,
reruns OCM layout and exact entry/report/terminal addresses. Parser requires
successPC/x0/x15,16writes/16reads,phase3/error0,exact final address/complement tag
and matching data; faults/malformed/missing/duplicate frames reject.
Two actual-Tcl/real-image/stale-pin controls PASS, report/model MMIO allowlist
mocked. Evidence `evidence/ddr-ocm-loader-offline-2026-10-23`. No hardware access
or A53 model execution claimed; library not yet called by parent lifecycle.
Next integrate optional source-pinned model stage AFTER same-boot no-master
capture into inherited-lease child and mandatory normal restoration; prepare
fresh nested manifests/negative controls, then one bounded no-DDR physical run.
Full DDR NOT_RUN/NOT_ADMITTED; PMU/core/history requirements unchanged.


## 2026-10-23 — OCM-resident model image linked/checked (offline)

Integrated bounded engine with OCM-only model callbacks, startup and16-slot
exception vectors. Physical DDR addresses are lookup tags into four OCM cells;
no DDR backend or deployment loader. AArch64 ELF vectorsfffc8000/entryfffc8800,
code3312bytes, all memory extents inOCM, stackfffe0000..fffe4000. Startup rejects
wrongEL/cacheMMU/DIF state, installs/readbacksVBAR, clearsOCMBSS, runsmodel;
exception terminal retains diagnostic registers. No cache/interrupt-mask changes.
Two tests PASS: actual model C executes on host; actual cross-linked ELF layout,
missing-runtime symbols and invalid-stack rejection. Existing layout checker
returns execution-stateNOT_PROVEN. No A53/QEMU execution/exception injection.
First assembler immediate-mask incompatibility fixed; failed output preserved.
Evidence `evidence/ddr-ocm-model-offline-2026-10-23` includes source/ELF hashes.

No hardware access, normal baseline unchanged. Full DDR NOT_RUN/NOT_ADMITTED.
Next dedicated OCM model entry/exception capture loader with explicit image and
layout pins, then no-DDR hardware qualification under mandatory restore. PMU/
secondary-core/history ownership must close separately before physical backend.


## 2026-10-23 — Bounded DDR pattern engine host/AArch64 object PASS (offline)

Added freestanding C engine with callback-only memory I/O, no physical backend
or loader. Complete unique/aligned address list validated before first I/O:
max8192words, both actual configured windows, MMIO gap excluded. Four phases
zero/ones/address tags/complement; write-all/barrier/read-all detects aliases.
First fault/mismatch returns phase/address/expected/actual and completed counts.
Four actual-C host-model controls PASS including alias/fault injection and invalid
range no-I/O. Freestanding AArch64 relocatable object compiles with warnings as
errors; no undefined runtime symbols. This is NOT an executable OCM image.
Evidence `evidence/ddr-pattern-offline-2026-10-23`; source/reproducer/limitations
in `diagnostics/ddr/bounded_test/README.md`. No hardware access, baseline unchanged.

Next OCM code/stack/address-list/report placement and existing exception capture
integration, plus explicit ownership admission. Callback timeout cannot interrupt
stalled physical AXI by itself. PMU/core/history ownership unresolved; full DDR
NOT_RUN/NOT_ADMITTED. No deployment command provided or physical stores executed.


## 2026-10-23 — No-master PL trained-window hardware PASS; normal restore PASS

Explicit new-build/image/helper gate added to trained observer only. Strict
build input/timing/netlist verification rerun before and under lease. CPU0 first
reaches positively stopped normal OCM observer terminal; diagnostic PL then
loaded without normal RTIO CSR preparation or AFI/AIB configuration changes.
PCAP same-boot context requires stable PL_DONE1 after load; all existing necessary
peripheral/master fields checked. No CPU1 worker/network runtime started in
candidate. Two gate controls plus five existing observer lifecycle controls PASS.
Fresh nested pins `evidence/no-master-boot-integration-2026-10-23`.

Physical full cycle132.586s under shared Genesys lease PASS, bitdf35fe96...58912d
loaded and PL_DONE observed. Candidate remains no-DDR-write observation only;
constant requests do not prove disposal of older PS transactions or PMU ownership.
Full DDR NOT_RUN/NOT_ADMITTED. Mandatory normal runtime restored192.168.2.3,
TTL/CoreDMA/analyzer ring-wrap/MonInj/Ethernet PASS; lease released. No Si/SD/
flash/OTP/Kasli changes. Raw evidence `evidence/no-master-boot-hardware-2026-10-23`.
Next offline design bounded OCM DDR diagnostic and explicit PMU/core/history
admission policy; do not repeat unchanged no-master load or bypass unresolved
ownership. No automatic destructive-test permission from this successful cycle.


## 2026-10-23 — No-master diagnostic Dell build PASS (not hardware)

Same jobartiq-no-ddr-master-20261023 completed exit0 in3min21s; session21743
finished. Collected files SHA-verified and strict input/IP/timing/DRC/routing
checks PASS. Post-route PS8 SAXIGP2ARVALID/AWVALID/WVALID each unique and
connected to GROUND; exact netlist proof report retained. Setup2.776ns,
hold0.055ns,pulse2.5ns; internal missing clocks/unconstrained endpoints0,
DRC violations0. Four output-delay omissions remain for blinking LED outputs.
BitSHAdf35fe96f15249a8afd7de516c8112bbe3230c4227488c5493105a3fbf58912d.
PSXCI unchanged selected1712fe0f...304d. Evidence/reports:
`evidence/no-ddr-master-build-pass-2026-10-23`; artifact inventory explicitly
not an executable hardware manifest. No hardware access, baseline unchanged.

Next integrate explicit new-build preflight and no-write trained-boot PL load
into mandatory candidate/normal-restore lifecycle; preserve fresh helper pins,
negative controls and old failure evidence. No automatic reuse of normal-runtime
CSR qualification against a no-CSR image. Full DDR NOT_RUN/NOT_ADMITTED; prior
transaction history/PMU ownership still separate from constant request netlist.


## 2026-10-23 — No-master diagnostic Dell build RUNNING

Fresh job `artiq-no-ddr-master-20261023` submitted using existing bounded remote
service/shared Dell build lock; host identity verified. SSH retained by submit
--wait (local exec session21743; preserve/poll, do not duplicate). Status active/
RUNNING at submission checkpoint. Explicit normalized PS XCI hash1712fe0f...304d
selected from prior qualified result, no automatic IP approval. Separate profile
allows no CSR map without changing local-RTIO required inputs. Post-route Tcl
requires unique PS SAXIGP2ARVALID/AWVALID/WVALID pins and each net TYPE GROUND;
missing pin or nonconstant net fails before bitstream. Result collector requires
exact three-net proof and report hash. Thirteen remote lifecycle/input/report
controls PASS including absent/changed constant-proof rejection.

Evidence `evidence/no-ddr-master-dell-build-2026-10-23`; source/artifact pins
retained. No build PASS/bitstream/hardware claim yet. No board access, baseline
unchanged; DDR NOT_ADMITTED. Next collect SAME job and review actual pin mapping,
timing/DRC/IP provenance; never relax a failed constant proof without inspection.


## 2026-10-23 — No-DDR-master diagnostic PL full HDL generated (offline)

Added separate Top variant `ddr-diagnostic`; normal variant defaults unchanged.
Enumerates exported PS slave AXI channels, rejects empty/incomplete/unreviewed
VALID inventory, and explicitly ties ARVALID/AWVALID/WVALID inactive. No RTIO/DMA
engine instantiated. Actual full PS/top generation confirms saxigp2 HP0 request
constants through imported aliases. Two unit controls PASS (six mock requests,
incomplete/unknown ports rejected). Reproducer `scripts/generate_no_ddr_master.py`
pins source helpers, actual PS XCI and all generated outputs, requires fresh path,
and invokes no Vivado. Evidence `evidence/no-ddr-master-hdl-2026-10-23`.
Generated artifacts in root state directory; no synthesis/bitstream/netlist or
physical validation claimed. Existing hardware manifests are historical pins,
not permission to re-pin their old image proofs to changed gateware source.

No hardware access; normal runtime remains last restored192.168.2.3. New request
inhibition does not resolve prior transactions or PMU/core ownership. Full DDR
NOT_RUN/NOT_ADMITTED. Next prepare explicit Dell build receipt/constant-netlist
checks for this variant, then bounded no-write boot/restore qualification before
any DDR writer. No AIB/AFI reset writes, flash/OTP/SD changes.


## 2026-10-23 — AIB route scope excludes an inferred HP0 drain certificate

Pinned AMD xpfw_aib source/header review: AFI_FS0/1 routes are named FPD->AFI_FS,
FS2 LPD->AFI_FS. No PL->AFIFM2->DDR exclusion established from these routes.
XPfw_AibEnable returns void after bounded ACK polling; a missing ACK only logs
and returns. Call completion must not be interpreted as isolation success.
Generated psu_ps_pl_isolation_removal_data requests PL power-up and polls power
status; that is not an HP0 outstanding counter. Two audit controls PASS, including
changed-route rejection; evidence `evidence/aib-route-audit-2026-10-23`.
No hardware access/AIB write, normal baseline unchanged, DDR NOT_ADMITTED.
Next prepare an explicit diagnostic PL profile without any DDR master and verify
its generated AXI outputs; qualify a new reset epoch separately rather than
repurposing reverse-direction isolation bits. PMU/core ownership remains open.


## 2026-10-23 — AFIFM2 reset differs from fabric reset (offline)

Pinned AMD source review: AFIFM2 has separate RST_FPD_TOP control mask0x200;
PMU generic handler asserts/releases controls. Generated psu_afi_config releases
AFI0..5 reset with mask0x1f80. This is not proof of HP0 outstanding completion
or disposal, and pl_resetn0 reset alone does not establish this PS reset action.
AMD UG1087 RDISSUE specifies configured maximum outstanding commands: field0
means one command, not zero pending transactions. Do not use RDISSUE/QoS limits
as an idle counter. Source anchors/hashes and reference URLs retained in
`evidence/afi-reset-audit-2026-10-23`; two audit controls PASS. No HW access/reset.
Next review isolation/quiesce acknowledgment semantics before a fixed read-only
observation plan. No AFI writes or arbitrary drain delay. Normal runtime remains
last restored192.168.2.3; full DDR NOT_RUN/NOT_ADMITTED, PMU ownership unresolved.


## 2026-10-23 — Generated HP0/reset topology audited (offline)

Reproducible anchor/hash audit confirms generated pl_resetn0 -> asynchronous
assert/two-flop sys_rst release, HP0 clock=sys_clk, sys-domain observer and
qualification tied0. Reset erases observer accounting; source and reset/CSR
simulation controls PASS. Generated GPIO bank5 toggle is visible, but this audit
does not establish PS-internal mapping or HP0 FIFO/reset/drain semantics.
Evidence `evidence/hp0-reset-epoch-audit-2026-10-23`; no hardware access.
Normal runtime remains last physically restored192.168.2.3. DDR NOT_ADMITTED.
Next inspect PS IP reset coverage/PS interconnect, then design a positively
qualified epoch or separately qualified no-PL diagnostic boot; never qualify
from reset+delay+zero alone. PMU future-owner exclusion also remains unresolved.


## 2026-10-23 — Physical PCAP context captured; normal runtime restored PASS

Single shared Genesys lease113.849s: trained FSBL/exception-aware OCM observer
and same-boot peripheral/master context PASS. Two identical PCAP samples:
status0xa0000a46, reset0x00000001, control0x00000001, direction0x00000000.
Reset control is asserted, PCAP selected, write direction selected. This
provides the missing context for prior status-only WR_IDLE0; it does not prove
an active transfer, completed transfer, permanent reset or exclusive ownership.
Previous failed idle criterion remains preserved. PMU ownership and PL/PS reset
and drain epoch remain unresolved; full DDR NOT_RUN/NOT_ADMITTED.

Normal runtime192.168.2.3 restored; physical TTL/CoreDMA/analyzer ring-wrap/
MonInj and Ethernet checks PASS. Lease released. No PCAP control writes, private
PMU retry, Si/SD/flash/OTP/Kasli changes. Evidence:
`evidence/boot-pcap-context-hardware-2026-10-23` (raw UART gzip plus byte hashes).
Next offline review PLHP0/reset epoch and owner exclusion before any DDR sweep;
no repeated unchanged capture required. USB absence/permission failures remain
historical; this successful run supersedes their current blockage.


## 2026-10-23 — PCAP context integration ready; physical capture blocked by absent USB

Fixed read-only AP0 capture now samples status/reset/control/direction twice
(eight reads), validates order/address/framing and pins vendor header plus all
execution dependencies. Separate `pcap_context_observation_only` profile preserves
the prior failed status-only criterion; no completion or DDR ownership inferred.
Fourteen offline tests PASS, including actual Tcl allowlist, nested manifest/ELF
preflight and lifecycle controls. Fresh inputs:
`evidence/boot-pcap-context-integration-2026-10-23`.

Bounded shared-lease attempt stopped opening the exact Genesys UART: USB serial
210383B7F02DA is absent. Candidate and automatic restoration both failed BEFORE
first reset/JTAG call; no board mutation occurred. Generic wrapper FAIL/restoration
FAIL retained, not replaced by PASS; current baseline cannot be reverified.
Evidence `evidence/boot-pcap-context-unavailable-2026-10-23/assessment.json`.
Reconnect Genesys USB to owning station, then verify exact identity and rerun
capture/restoration. No alternate UART/board, PMU retry, Si/SD/flash/OTP write.
DDR NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — PCAP status requires reset/mode context (offline)

AMD XFpga_PcapInit releases reset/selects PCAP/write direction before transfer;
write-completion waits WR_IDLE, readback waits RD_IDLE. FSBL bitstream path
asserts PCAP reset after transfer. These source paths show why status alone
cannot distinguish reset/disabled context from incomplete transfer; no reset/
mode/direction values were captured in prior failed run. Do not retrospectively
mark that run PASS or infer ongoing transfer. Added read-only four-register plan
(status/reset/control/direction) checked against actual xilfpga header. Two
field-independence/invalid-sample tests PASS; source hashes/line anchors in
`evidence/pcap-control-plan-2026-10-23`. No hardware access or criterion change.
Next integrate contextual read-only capture, report observation-only rather than
inventing a transfer-completion rule; retain prior criterion failure and PMU gap.
DDR write admission remains closed; no controller write/reset/reconfiguration.


## 2026-10-23 — PCAP read complete, idle criterion FAIL; restored PASS

Bounded trained-boot profile cycle114.904s under shared Genesys lease.
Two physical PCAP status reads0xffca3010 identical0xa0000a46: read_idle1,
write_idle0,PL_INIT1,PL_DONE0. AP0 access succeeded; conservative read+write-idle
criterion not met, entire candidate FAIL. No controller write/status clear/reset
or reprogramming used to force acceptance. This is not proof of active transfer:
PCAP reset/enable/direction and unconfigured-PL status semantics remain to review.
Other observations retained; PMU omitted explicitly/ownershipNOT_PROVEN.
Normal runtime restored192.168.2.3 with TTL/CoreDMA/analyzer ring-wrap/MonInj/
Ethernet PASS; lease released. No Si/SD/flash/OTP/Kasli writes. Evidence
`evidence/boot-pcap-hardware-2026-10-23`. Full DDR remains NOT_RUN/NOT_ADMITTED.
Next offline inspect AMD PCAP reset/control/direction sequencing and status
meaning before changing any criterion; no blind retry or register mutation.


## 2026-10-23 — PCAP trained-boot profile integrated (offline)

Added source-pinned PCAP parser/preflight and fixed two-read AP0 Tcl0xffca3010.
Collector now accepts only two explicit inventories: historical private-PMU
attempt, or ZDMA/CSU/RPU/APU/PCAP without failed private-PMU probe. New profile
reports not_observed=['pmu'] and pmu_ownership=NOT_PROVEN; no suppress-as-PASS.
Necessary PCAP read/write-idle fields participate in candidate rejection, not
DDR admission. Nine offline tests PASS including real Tcl two-addressed reads,
missing/malformed frames, nested pins and mandatory restoration. Fresh manifest
`evidence/boot-pcap-integration-2026-10-23`. No hardware access.
Next single bounded trained-boot PCAP capture/normal-restore/validation; retain
PMU access failure and unresolved ownership. No PCAP reset/program/status writes.
DDR write admission remains closed.


## 2026-10-23 — AMD PCAP status and PMU option review (offline)

Existing AMD XFpga_PcapStatus returns Xil_In32(CSU_PCAP_STATUS); maintained driver
waits separately on WR_IDLE/RD_IDLE. Source-checked status plan0xffca3010 decodes
read/write idle, PL_INIT/PL_DONE independently, retains other status bits; no
PROGRAM/RDWR/RESET/CTRL writes or configuration readback. Two decoder tests and
changed-address rejection PASS. Actual header/source hashes and anchors in
`evidence/pcap-status-plan-2026-10-23`. Hardware NOT_RUN.
PMU maintained ENABLE_PM_VAL option gates PM module registration; disabled path
ModPmInit is empty. This would remove those PM IPI/event handlers, not prove
whole-PMU inactivity: other modules/ROM, FSBL PM setup dependencies, DDR callbacks
and wake/reset effects must be reviewed before any diagnostic image. No option
changed or image built. Next integrate bounded PCAP status observation into a
trained-boot profile that explicitly excludes the known failed private-PMU AP0
probe; keep PMU ownership unresolved, never suppress its failure as a PASS.
DDR write admission remains closed. No hardware access.


## 2026-10-23 — Consolidated DDR admission gaps (offline)

Published `diagnostics/ddr/ADMISSION_STATUS.md` with evidence-scoped requirement
matrix and three unresolved groups: PMU wake/access authority, same-trained-boot
PL/PS reset epoch, and PCAP controller ownership. Six existing JSON reports hashed
in `evidence/ddr-admission-review-2026-10-23/review.json`; checked successful
restorations, active128samples/finalzero, failed PMU attempt and different boot
manifest hashes. No combining separate boots into admission. Linked current table
from README and DDR guide, clarified historical checkpoint status. No hardware
access/repeated tests. Next maintained AMD PMU diagnostic configuration/telemetry
and PCAP status source review. Full DDR test remains NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Physical active observer/workload/final-zero cycle PASS

Single shorter-workload cycle156.565s under shared Genesys lease PASS.
Workload128traces completed phase1+phase2/exit0 in8.536s. Sampling interval
0.403..6.460s stayed fully within workload:128/128nonzero counts, peak27,
all flags0. Initial/final pairs outstanding0/flags0. Physical active-accounting
and sampled return-to-zero demonstrated, not full AXI conservation or historical
PS drain proof; epoch qualification remains0. Shortened workload resolves observed
failure in this run without increasing firmware30s command timeout; previous
failed long-workload evidence retained. Candidate TTL/CoreDMA/analyzer ring-wrap/
MonInj/Ethernet PASS, then normal bit/runtime restored192.168.2.3 and same tests
PASS. Lease released. No Si/SD/flash/OTP/Kasli writes. Evidence
`evidence/dma-observer-short-hardware-2026-10-23` includes overlap timings and
raw samples/workload/restore qualification. No further unchanged active retries.
Next offline consolidate precise DDR admission gaps: PMU/private register access,
PL/PS reset epoch and PCAP ownership; use this observer as diagnostic evidence,
not an automatic write-test permit. DDR writer still NOT_RUN/NOT_ADMITTED.


## 2026-10-23 — Long workload conflicts with kernel command watchdog (offline)

Adjacent qualified CPU0 kernel_lwip.c sets started=ticks on commands and when
busy elapsed>frequency()*30 sets dead,clearsbusy,sends header8/close. Physical
error KernelStartupFailed is consistent with this path. Old512playback nominal
schedule38.7072s exceeds30s; this is a source-supported timing conflict, not a
captured CPU timeout trace. Shortened only test workload to128playbacks nominal
9.6768s; firmware timeout unchanged. Actual ARTIQ compilation PASS, new ELF hash
and source anchors pinned in `evidence/dma-observer-short-workload-2026-10-23`.
Also preserve decoded sampler JSON/timestamps/exit code when later workload fails,
and print child result for parent error visibility. Four concurrency/partial-result
controls and two candidate-pin/restoration controls PASS; fresh manifest preflight
PASS. No hardware access. Next one bounded retry of shorter workload, require
phase1+phase2 and finalzero with baseline restore; no guarantee on nominal timing.
DDR admission unchanged/closed, previous failed run retained.


## 2026-10-23 — Physical active observer detected bursts; workload FAIL/restored

One bounded active cycle under shared Genesys lease167.043s. Candidate loaded,
initial outstanding0/flags0. Workload phase1 observed, complete128pair sample
frame:128nonzero count samples, peak27, all flags0. This is physical positive
active-accounting observation, not conservation/drain proof. Workload then exited
with host protocol error KernelStartupFailed(expected KernelFinished), phase2
missing. Entire candidate FAIL; no successful final idle/drain qualification.
No blind retry or increased stress. Raw workload/sampling logs and separately
decoded sampling in `evidence/dma-observer-active-hardware-2026-10-23`.
Mandatory normal runtime restoration PASS192.168.2.3; physical TTL/CoreDMA/
analyzer ring-wrap/MonInj/Ethernet PASS. Lease released. No Si/SD/flash/OTP/Kasli
writes. Root cause of long-workload kernel/protocol failure NOT_PROVEN.
Next offline inspect worker/protocol failure paths and workload timing/return
handling; preserve decoded sampling if later workload completion fails. No repeat
hardware before a specific reviewed change. DDR write admission stays closed.


## 2026-10-23 — Active workload/sampling lifecycle integrated (offline)

Added inherited-Genesys-lease child: starts compiled ARTIQ workload, waits for
phase1 (20s bound), samples fixed128pairs via bounded45s XSDB, waits for exact
phase2 and workload exit (90s total). Records whether workload stayed active
through sample end. Cleans complete workload process group on every exit;
SIGTERM converted to failure so cleanup/restoration can proceed. Parent mode
--observer-active requires pinned diagnostic observer manifest, excludes boot/
fault/extended modes, runs before normal debug/Ethernet and final idle read,
then always restores baseline. All source helpers/workload explicitly pinned.
Three concurrency/start-timeout/marker/error-cleanup tests and two candidate
build-pin/restoration controls PASS; real offline preflight PASS. Evidence
`evidence/dma-observer-active-integration-2026-10-23`. No board access this step.
Next one bounded physical active cycle; preserve allzero as INCONCLUSIVE, no
stress/retry loop. Normal baseline unchanged; no full DDR write admission.


## 2026-10-23 — Active DMA workload/sampler prepared (offline)

Added bounded diagnostic experiment128pulses/trace,512handle playbacks,
trace duration3200000mu, final wait_until_mu before completion report. Actual
ARTIQ static compilation PASS; kernel ELF hash retained. Added fixed256read Tcl
(128pairs,10ms intersample delay) and strict parser: unknown bits/errors/epoch
assertion fail, allzero counts explicitly INCONCLUSIVE_NO_NONZERO_SAMPLE.
Two parser/real-Tcl address-count test groups PASS. Evidence
`evidence/dma-observer-active-offline-2026-10-23`. No hardware access.
Next integrate simultaneous bounded workload/sampling under existing inherited
Genesys lease, require both workload phase markers and final zero/error-free
probe, always restore baseline. Do not claim physical active counting if no
nonzero sample is observed; no retry loop or increased stress without review.
DDR write admission stays closed; existing diagnostic bit can be reused.


## 2026-10-23 — Optional observer runtime hardware PASS / baseline restored

Integrated explicit observer-build input hash and source-helper pins into existing
candidate parent; strict build input/timing/DRC checks rerun before and under lease.
Observer candidate excludes boot/OCM/fault modes; four-read probes before/after
normal debug/Ethernet tests validate stable zero count/error-free fields with
quiet/epoch0. Two offline actual-build/stale-pin/restoration test groups PASS.
Physical full candidate+normal-restore cycle152.61s under shared Genesys lease
PASS. Diagnostic bit9649c982 loaded with known baseline firmware: before/after
samples outstanding0,flags0. Physical TTL/CoreDMA/analyzer ring-wrap/MonInj/
Ethernet PASS on candidate, then normal bit/runtime restored and same tests PASS,
IP192.168.2.3. Lease released. No Si/SD/flash/OTP/Kasli writes.
Evidence: `evidence/dma-observer-runtime-hardware-2026-10-23`; pinned manifest/tests
`evidence/dma-observer-runtime-integration-2026-10-23`.
Idle samples do not prove the observer counted real in-flight bursts physically;
next prepare bounded active-workload observation to capture nonzero outstanding
and return to zero, or safely bound sampling without a claim if too fast. Epoch
qualification remains0; PMU access/ownership and DDR write admission unresolved.
Do not leave diagnostic image as normal baseline; restoration completed.


## 2026-10-23 — Dell observer implementation PASS; hardware NOT_RUN

Same session-held job finished exit0; retrieved files match remote SHA-256.
Strict input/IP/timing/DRC/route checker PASS. Setup1.728ns, hold0.003ns,
pulse2.5ns; internal no_clock/unconstrained endpoints0. Existing external I/O
coverage limitations no_input_delay1/no_output_delay5 remain; DRC only reviewed
RTSTAT-10 warning. BitSHA9649c982dc8353fc6f9b83f5397707143ff1dc4526fc104292aa1512cc2cafca.
Evidence/reports: `evidence/dma-observer-build-pass-2026-10-23`.
Staged candidate inventory combines this optional diagnostic PL/map with known
normal baseline firmware. Inventory is NOT executable yet: current parent hardcodes
prior release build-input binding. Next add explicit hash-bound build receipt and
read-only observer before/after runtime qualification, negative preflight tests,
then bounded physical candidate/restore cycle. Do not bypass current gate by
replacing the prior-release evidence manifest. No board access; normal runtime
unchanged. No DDR write admission, epoch qualification tied0.


## 2026-10-23 — Dell logout interruption identified; session-held retry queued

User journal shows entire user-manager shutdown/exit at09:41:18, including the
observer service; loginctl Linger=no. Evidence supports session shutdown causing
SIGTERM, not a synthesis failure; external trigger of logout remains unknown.
No explicit project stop instruction found in coordination. Added opt-in submit
--wait: persistent SSH waits for bounded systemd user service(RuntimeMaxSec10800),
no lingering/daemon/host-setting change. Two status/command tests PASS.
Fresh job artiq-dma-observer-session-20261023 submitted; exact generated inputs
identical to interrupted job, checked by manifest equality. Service active,
WAITING_FOR_BUILD_LOCK; original artifacts preserved. Live local exec session96801
must be polled, not duplicated. Evidence `evidence/dma-observer-session-build-2026-10-23`.
No hardware access/buildPASS. Next collect same retry after completion, inspect
reports/hash invariance; do not resubmit while this service remains active.


## 2026-10-23 — Dell observer service interrupted; stale status corrected

Same job artiq-dma-observer-20261023 has no exit.json. Systemd journal records
Stopping/Stopped at09:41:18 and container SIGTERM; service inactive. Cause/actor
unknown, no automatic restart or duplicate job. Previous state.txt RUNNING was
stale, not build progress. Added status query combining service activity with
exit receipt; test rejects inactive RUNNING/WAITING, preserves terminal returncode.
Live query now INCOMPLETE_SERVICE_INACTIVE. Raw partial console/journal in
`evidence/dma-observer-build-interrupted-2026-10-23`; no build/timing/bitstream PASS.
Separately added full AXI->CSR simulation showing writes0xffffffff to both
observer status addresses cannot change counter/epoch/quiet; PASS0.742s.
No hardware access; baseline unchanged. Next inspect interruption coordination
before any resubmission; safe offline candidate-probe lifecycle work remains.


## 2026-10-23 — Dell observer build running; offline probe prepared

Existing job artiq-dma-observer-20261023 now RUNNING, no duplicate submission.
Prepared fixed four-read AP0 diagnostic CSR Tcl plus strict ordered-frame/map
validator. Exact address/order/count Tcl mock PASS; incomplete/duplicate/wrong
address/unexpected quiet or epoch assertions reject. Zero local count is decoded
only, never PS drain admission. Script intended only for verified observer image
under parent Genesys lease through mandatory normal restoration. No board access;
current normal runtime has no observer CSR bank and must not be probed with it.
Evidence `evidence/dma-observer-probe-offline-2026-10-23`. Next collect SAME Dell
job and verify reports/IP hashes, then integrate bounded candidate probe lifecycle.
DDR writes remain closed; full observer build/hardware still NOT_QUALIFIED.


## 2026-10-23 — Full observer PS/PL HDL generated; Dell build queued

Extended build_rtio_debug.sh with validated DMA_OBSERVER=0/1 environment option;
default0 unchanged. Generation pins LocalRTIO/DMA and both observer modules,
including tracked source patch identity. Full PS/top HDL plus CSR/init/Tcl/IP
files generated without Vivado;42first-stage CDC registers, standalone CSR map
byte-content equivalence PASS. Used verified PS export and explicitly selected
prior normalized XCI SHA1712fe0fe3f57bddb295133cf851956939ceda3391a96e160d3687004a2f304d.
Dell hostname verified; job artiq-dma-observer-20261023 submitted with transferred
file hashes verified. State WAITING_FOR_BUILD_LOCK; no preemption. Evidence
`evidence/dma-observer-full-build-2026-10-23`. No build PASS or new bitstream claim.
No hardware access. Next collect same remote job, inspect timing/DRC/IP hashes,
then design bounded optional diagnostic probe/restoration before board use.
DDR write admission stays closed; observer epoch qualification remains0.


## 2026-10-23 — Optional diagnostic DMA observer integration, HDL PASS

Added --dma-observer only for local-rtio-dma. Default Top/LocalRTIO constructors
retain prior behavior. Optional read-only bank6 exports outstanding0xa0003000
and flags0xa0003004; existing register map including analyzer unchanged by test.
Epoch qualification tied0, no arm/clear write CSR. Monitor shares sys clock/reset
with local RTIO: reset history loss remains explicit, not PS drain proof.
Two optional integration/map/invalid-mode tests PASS; existing physical-interface
AXI->CSR->RTIO/TTL simulation regression PASS. Standalone LocalRTIO Verilog
elaboration PASS; no full PS top or Vivado run/hardware programming.
Evidence/map/artifact hashes: `evidence/local-dma-observer-2026-10-23`.
Next inspect full generated PS-top HDL and explicit source bundle, then build
optional diagnostic on Dell under shared build lease. Do not replace normal
runtime or infer DDR admission from this instrumentation. PMU AP0 unresolved.


## 2026-10-23 — Observer reset-history test and status CSR prototype PASS

Added two read-only CSRStatus objects: outstanding and flags(accounting_error,
response_error,quiet,epoch_qualified). Qualification deliberately tied0; no host
arm/clear CSR, no allocated addresses, no production wiring/FPGA build.
Independent PS-side scoreboard retains accepted bursts while ResetInserter resets
the monitor: localcount0 does not certify drain, quiet/epoch remain0. Late RLAST
sets accounting error. Two simulation/CSR/RTL inspection test groups PASS.
Initial testbench manual count expected one request while ARVALID stayed high
for two cycles; replaced it with an independent per-handshake scoreboard.
Evidence `evidence/axi-observer-reset-csr-2026-10-23`. No hardware access.
Next integrate status-only observer into optional diagnostic gateware, preserving
normal CSR ABI; review reset/clock scope and generate HDL offline before a Dell
build. No epoch qualification mechanism or DDR write admission implemented.


## 2026-10-23 — Passive observer with actual DMA simulation PASS

Extended existing real-DMA backpressure bench with passive observer and independent
AR/RLAST scoreboard comparison every cycle. All24 combinations of AXI delay0/3/17,
CRI stall0/31, responseOKAY/SLVERR and trigger0/1 PASS. No legal-run accounting
errors; completion drains to zero; SLVERR sets sticky observer response error and
prevents quiet even after drain. Negative isolated-DMA-reset test also PASS:
DMA IDLE does not clear the independently running observer's outstanding count,
which stays nonzero with quiet0 when PS responses are withheld. Production DMA
source/gateware unchanged. Evidence summary/pins:
`evidence/axi-read-observer-dma-2026-10-23/results.json`.
No hardware access or FPGA build; PMU AP0 access remains unresolved.
Next define observer CSR/reset epoch wiring and verify monitor-reset loss of
history against an independent owner model before planning a Dell build.
DDR writes remain NOT_ADMITTED; simulation quiet is not physical drain proof.


## 2026-10-23 — Passive PL AXI read observer prototype (simulation only)

Added standalone diagnostic Migen prototype counting accepted AR versus accepted
RLAST, with saturating bounds, sticky accounting/response errors and quiet output
requiring separate external epoch qualification. Newly reset monitor never asserts
quiet without that qualification; zero local count cannot certify prior external
transactions drained. It drives no AXI signals and is NOT integrated into current
bitstream/CSR/reset tree. Three simulation groups PASS: stalls/handshakes, overflow/
unmatched completion/error stickiness and unqualified fresh-reset state.
Evidence `evidence/axi-read-observer-2026-10-23`. No hardware access or FPGA build.
Not an AXI protocol checker: no per-ID or beat-length validation, no end-to-end
PS drain proof. PMU AP0 access remains failed/unresolved; no retry performed.
Next simulate observer alongside actual DMA and independent bus accounting,
including completion/backpressure/reset cases, before any integration/build.
DDR writes remain NOT_ADMITTED; production gateware unchanged.


## 2026-10-23 — PMU AP0 read rejected; normal restoration PASS

Physical combined diagnostic under shared Genesys lease: candidate FAIL at first
PMU read0xffd40024, AXI AP transaction error, DAP status0x30000021. No PMU
sample obtained; no repeated/force-access/read-alias workaround. Known PMU-local
header addresses are not proven AP0-accessible. Do not infer a board defect or
PMU values from this failure. Earlier raw master frames retained but enclosing
combined candidate remains FAIL. Full cycle115.36s; mandatory normal restore,
physical TTL/CoreDMA/analyzer ring-wrap/MonInj/Ethernet PASS at192.168.2.3.
Lease released. No Si/SD/flash/OTP/Kasli writes. DDR test NOT_RUN/NOT_ADMITTED.
Evidence: `evidence/boot-pmu-hardware-2026-10-23`, raw failure and restoration logs.
Next offline inspect PMU-local address visibility and maintained AMD interfaces;
do not repeat the failed AP0 read without a reviewed change. Independent PL HP0
reset/drain source audit remains safe and authorized while PMU access is unresolved.


## 2026-10-23 — Same-boot PMU event capture integrated (offline)

Added fixed Tcl12reads (six reviewed PMU registers twice), strict frame parser,
vendor/plan/helper preflight and same-boot collector integration. Exact cable PSU
selection, inherited shared Genesys lease and parent restoration preserved.
No ACK/event/mask writes or force-access fallback. Pending/signal/enable fields
remain observations only; PMU future-wake exclusion and DDR admission unresolved.
Nine offline tests PASS including real Tcl exact read addresses/order/count,
malformed frames, nested pin rejection and parent restoration controls. Complete
fresh nested manifests: `evidence/boot-pmu-integration-2026-10-23`.
Physical DAP accessibility NOT_RUN. Next bounded diagnostic/read/restore cycle;
if access fails, retain error and restore without a force-access retry. No DDR writer.


## 2026-10-23 — PMU event observation allowlist (offline)

Source-checked six-register plan: IOMODULE GPI1/GPI2/IRQ_PENDING/IRQ_ENABLE
0xffd40024/28/34/38; LOCAL GPI1_ENABLE/GPI2_ENABLE0xffd60224/228. Two samples,
32-bit reads only. Processor wake signal/enable bits decoded separately; masked
signal is only a current observation. Excludes IRQ_ACK, IPI acknowledgements,
enable/disable writes and event clearing. Actual DAP accessibility NOT_RUN;
no force-access fallback permitted. Vendor headers, source read/ack line anchors
and decoder controls: `evidence/pmu-event-plan-2026-10-23`. Two tests and changed
address rejection PASS. No hardware access. Next integrate fixed leased capture
with existing same-boot lifecycle and test strict frame/timeout behavior offline;
PMU future-wake and DDR ownership remain unresolved. No DDR write admission.


## 2026-10-23 — PMU wake authority routes audited (offline)

Pinned current PMU ELF9f5c58c5 contains PmIpiHandler/PmProcFsm/PmProcWake/
PmMasterWake. Adjacent source routes: PM IPI handler -> PM_REQUEST_WAKEUP ->
permission checks -> PmMasterWakeProc -> PM_PROC_EVENT_WAKE -> processor wake
callback; hardware GPI wake handler is registered for A53/R5 wake events; slave
wake can call PmMasterWake. APU callback delegates to ROM; RPU callback sets
NCPUHALT after ROM reset handler. SLEEP_WHEN_IDLE does not disable PM service.
This is capability evidence, not proof an event occurred or is currently enabled.
Source hashes/line anchors and linked symbol checks reproduced by
`scripts/audit_pmu_wake_routes.py`; evidence `evidence/pmu-wake-audit-2026-10-23`.
Positive anchor/hash and missing-anchor rejection controls PASS. No hardware access.
Cannot close future-wake exclusion from two sampled reset values. Do not stop
PMU or change event masks without a separately reviewed, restorable policy.
Next offline identify non-destructive wake mask/status register observations and
inspect PL HP0 reset/drain coverage. DDR write admission remains closed.


## 2026-10-23 — Same-boot APU reset controls physical PASS

110.194s diagnostic/restore/validation cycle under shared Genesys lease PASS.
CRF RST_FPD_APU0xfd1a0104 read twice0x300e: CPU1/2/3 soft-reset controls1,
CPU2/3 POR controls1, CPU0soft/POR0, CPU1POR0, L2reset0, unknown bits0.
These are stable sampled controls, not proof that PMU cannot later release reset.
Existing same-boot ZDMA/CSU/peripheral necessary fields also PASS; DDR test
NOT_RUN/NOT_ADMITTED. Normal runtime restored192.168.2.3, physical TTL/CoreDMA/
analyzer ring-wrap/MonInj/Ethernet PASS; lease released. No Si/SD/flash/OTP/Kasli
writes. Raw logs/hashes and qualification: `evidence/boot-apu-hardware-2026-10-23`.
Next offline PMU event/request and PL HP0 reset/drain audit; do not repeat this
unchanged hardware cycle. Remaining PMU/PL/PCAP ownership unresolved.


## 2026-10-23 — APU reset-control same-boot integration (offline)

Added fixed read-only Tcl for two32-bit CRF RST_FPD_APU reads0xfd1a0104,
plus strict ordered-frame parser and vendor-header/plan/helper preflight. Extended
the existing same-boot collector with APU controls after ZDMA/CSU/RPU. Exact
cable/PSU selection, parent shared lease and mandatory restoration remain intact.
Soft/POR/L2 reset controls and unknown bits are observations, not automatic DDR
admission or PMU-release exclusion proof. Fresh complete nested pins in
`evidence/boot-apu-integration-2026-10-23`. Nine offline tests PASS including
real Tcl read-address/count controls, malformed frames, stale pins and restoration.
Hardware NOT_RUN. Next bounded combined hardware capture/restore/qualification,
then PMU request/event authority and PL HP0 reset/drain audit. No DDR writer.


## 2026-10-23 — APU reset plan and PMU core-control source audit (offline)

Reviewed PMU pm_proc.c: RPU0 sleep enables AIB isolation, asserts reset,
clears NCPUHALT, deasserts reset, disables isolation. Wake calls ROM R50 reset
handler then sets NCPUHALT. APU wake delegates to ROM. This source sequence is
consistent with observed RPU reset0/NCPUHALT0, but does not prove execution or
exclude future PMU wake. Do not require held-reset as the only possible RPU
idle model, or silently invoke sleep/wake callbacks during observation.
Added source-checked CRF APU reset-control plan at0xfd1a0104: four soft-reset,
four POR bits and L2 reset decoded separately, unknown bits retained. Two decoder
tests and two changed-header controls PASS; actual vendor header validation PASS.
Evidence `evidence/apu-reset-plan-2026-10-23` pins header and PMU source/anchors.
No hardware access. Next integrate two fixed APU reset-control reads into the
same-boot observation, then review PMU request/event paths and PL HP0 drain.
DDR writes remain NOT_ADMITTED; no policy to stop PMU or mutate core resets added.


## 2026-10-23 — Combined same-boot master hardware observations PASS

104.687s full reset/trained-FSBL/EL3-OCM/peripheral/master/restoration cycle PASS
under shared Genesys lease. Sequential same-boot observations: all16 ZDMA
channels STS/CTRL2=0 twice; both CSU STS=0 twice; GEM RX/TXdisabled,
SD transfer/inhibit fields0, QSPI DMA STS0. RPU global0x50, configs0x4/0x4,
statuses0x3f/0x38, clock0x03000302, reset0xfc0, stable. Metadata CPU0suspended1,
CPU1Reset/suspended0, CPU2/3PowerOnReset/suspended0, R50Halted/suspended0,
R51LockStepMode/suspended0. Metadata labels do not establish held-reset/cache
ownership. Positive core/reset and PMU/PL/PCAP/drain requirements still unresolved;
DDR writer NOT_RUN and NOT_ADMITTED. Normal runtime restored192.168.2.3;
physical TTL/CoreDMA/analyzer ring-wrap/MonInj and Ethernet PASS. Lease released.
No Si/SD/flash/OTP/Kasli writes. Raw logs/hashes and physical restoration evidence:
`evidence/boot-master-hardware-2026-10-23`. Next offline audit PMU/core reset
control and PL HP0 reset/ownership, then prepare necessary register observations;
do not repeat unchanged combined capture without new coverage.


## 2026-10-23 — Same-boot ZDMA/CSU/RPU/core observation integrated (offline)

Extended normal trained exception-observer child with optional master_inputs:
ZDMA64reads, CSU4reads plus six core metadata queries, RPU14reads. Existing
fixed Tcl/parsers are reused, sequentially after peripheral observation and before
normal runtime startup. Parent pins nested manifests, vendor inputs and complete
execution dependencies before and under shared lease. Child rechecks inputs;
nonquiet ZDMA/CSU fields fail candidate and require normal restoration. RPU/core
states stay observations only, never a DDR write admission. No new register writes.
Six boot-window test groups and four observer regression tests PASS; malformed
frames/stale nested pins reject. Fresh execution manifests and test logs in
`evidence/boot-master-integration-2026-10-23`. Hardware NOT_RUN at this checkpoint.
Next physical bounded combined observation/restore/validation cycle; remaining
PMU/PL/PCAP ownership and transaction-drain proof still unresolved.


## 2026-10-23 — Physical same-boot peripheral observation PASS

93.081s bounded diagnostic/restoration cycle under shared Genesys lease PASS.
Trained FSBL -> exception-aware EL3 OCM observer -> two peripheral samples in
same boot, before network runtime/CPU1 worker. GEM0 NWCTRL0 (RX/TX disabled),
SD1 present-state0x1f70000; decoded transfer/inhibit bits0,
QSPI DMA STS0. All necessary observed fields PASS; DDR test NOT_RUN and admission
stays closed for remaining core/PMU/PL/PCAP/DMA ownership/drain requirements.
Normal runtime restored192.168.2.3, physical TTL/CoreDMA/analyzer ring-wrap/
MonInj and Ethernet tests PASS. Lease released. No Si/SD/flash/OTP/Kasli writes.
Evidence: `evidence/boot-peripheral-hardware-2026-10-23` includes raw logs/hashes,
observer results and restoration qualification. Next extend in-window observation
to existing ZDMA/CSU/RPU/core inventory without admitting DDR writes.


## 2026-10-23 — Same-boot peripheral observation integrated (offline)

Optional peripheral_inputs manifest now binds the existing source-checked
GEM/SD/QSPI read plan and every parser/helper script into observer preflight,
repeated under the parent Genesys lease. Normal exception-aware OCM observer
runs first; its child then reads the three registers twice before any normal
network runtime/CPU1 worker starts. Active RX/TX, SD transfer/inhibit, QSPI
busy/outstanding/FIFO/unknown or unstable samples fail the candidate; parent
restoration lifecycle remains mandatory. No auto-stop/reset/drain workaround.
Fixed child exception handling to replace any earlier PASS with FAIL when a
later observation fails. Necessary quiet fields never authorize DDR writes.
Three new test groups (field/unstable/missing controls, nested pin/mode rejection,
parent restoration) and four exception-observer regression tests PASS. Fresh
manifests and offline preflight: `evidence/boot-peripheral-integration-2026-10-23`.
Historical evidence pins retained; regression test generates temporary current
pins. Hardware NOT_RUN. Next bounded physical observer/read/restore window,
then extend same-window coverage to remaining CSU/ZDMA/RPU/core/PL owners.


## 2026-10-23 — Diagnostic FSBL/PMU Ethernet boot-window audit (offline)

Pinned diagnostic FSBL8eb8ddde/PMU9f5c58c5 match existing observer inputs;
ELF symbol inventories have no named XEmacPs/lwIP/netif entry points. Source
JTAG branch returns before DeviceInit and takes stage4/handoff; generated PS
init releases GEM0 reset. PMU includes GEM reset/ROM callback definitions.
These facts do not prove live DMA absence or PMU inactivity. Source hashes and
line anchors: `evidence/fsbl-network-window-2026-10-23`; reproducible audit script
added. `diagnostics/ddr/BOOT_WINDOW_OWNERSHIP.md` defines required in-window
observations, reject/restore policy and still-closed DDR write admission.
No hardware access. Next integrate existing read-only peripheral/master frames
into the trained-observer lifecycle, before network runtime/CPU1 worker startup.


## 2026-10-23 — Qualified runtime GEM memory audit (offline)

Audited the normal CPU0 ELF, SHA29f9a64abeb88ab724ca8e6d372d5f7f0cf51080e3790efbcf1040201e8947c3.
Linked emac_bd_space is [0x800000,0xa00000), TX/RX pbuf pointer tables
[0x600000,0x600800)/[0x600800,0x601000). PBUF_POOL and lwIP heap are also
in low DDR; exact half-open symbol ranges in `evidence/gem-memory-audit-2026-10-23`.
Adjacent AMD source writes q->payload into TX descriptors, allocates RX pbufs
from PBUF_POOL and reserves64KiB per RX/TX descriptor area. Thus descriptor
exclusion alone cannot protect Ethernet payloads. XEmacPs_Stop disables
interrupts and RX/TX but contains no DMA-drain polling. Reset documentation
also warns descriptor lists survive reset. Source hashes/line anchors retained;
this is not a reproducible source-to-binary equivalence proof or live pointer dump.
Two audit test groups PASS (missing/duplicate/overlap/type/address controls).
No hardware access or changes. Destructive DDR remains NOT_ADMITTED.
Next inspect the diagnostic FSBL/PMU boot path to establish whether GEM is
started there at all, then define a boot-window ownership gate instead of
assuming that stopping a running networked CPU stops the Ethernet master.


## 2026-10-23 — Live GEM/SD/QSPI observation complete

Source-pinned bounded wrapper acquired shared Genesys lease and read three
fixed32-bit registers twice,20ms sample interval. Both samples identical:
GEM0 NWCTRL0x1c (RX/TX enabled), SD1 present-state0x1f70000 (reviewed command/data
inhibit and read/write/data-active bits all0), QSPI DMA STS0 (busy/outstanding/
FIFO/done/unknown bits0). Running Ethernet is an active potential DDR master;
these observations do not establish descriptor ownership or transaction drain.
Evidence: `evidence/peripheral-dma-hardware-2026-10-23`, raw SHA-256
`159485c06787b707b52e0efb7cc18ba5d1ae28d9a0f827576a8990d2a389c189`. Four offline test groups PASS, including
execution of actual Tcl against a strict read-address mock and malformed-frame
rejection. No stop/reset/write/FIFO/interrupt-ack/force-access/UART/network tests.
Lease released; baseline configuration unchanged; no fresh network qualification.
Full DDR destructive testing stays NOT_ADMITTED. Next audit linked GEM descriptor
and receive-buffer allocation plus a diagnostic-window shutdown/ownership policy.


## 2026-10-23 — PS peripheral DMA observation plan (offline)

Added source-checked register allowlist for instantiated GEM0 network control
(0xff0b0000), SD1 present state (0xff170024), QSPI DMA destination status
(0xff0f0708), all32-bit. Validated exact base addresses and17 offset/field
macros against four actual PMU BSP headers; SHA-256 provenance is in
`evidence/peripheral-dma-plan-2026-10-23/read-plan.json`. Three unit groups PASS,
including mutation of every expected definition and malformed-sample rejection.
No hardware access. Planned observations intentionally omit interrupt/status
acknowledgements, FIFOs/data ports and triggers. QSPI done count means
unacknowledged completions, not successful transfer proof. GEM RX/TX enables
cannot establish idle or drained descriptor rings. SD command/data activity
fields do not establish exclusive ownership. USB/SATA/PCIe/PCAP and PMU/core/PL
owners are not covered by this allowlist. Full DDR writes remain NOT_ADMITTED.
Next add source-pinned bounded read-only capture under the shared Genesys lease,
then audit active-runtime GEM descriptor/buffer ownership for the diagnostic handoff.


## 2026-10-23 — Read-only RPU hardware capture complete

Source-pinned wrapper under the shared Genesys lease read the seven fixed
RPU/CRL registers twice (14 reads, 20 ms between samples). Both samples agree:
global control0x50, R50/R51 config0x4, status0x3f/0x38,
clock control0x03000302, LPD reset control0xfc0. SLSPLIT=0;
NCPUHALT=0 for both cores, NVALRESET=1 for both; R50/R51/AMBA reset
control bits=0; both reviewed clock enable bits=1. This is not held-reset proof.
No core selection/stop/reset, register write, UART/network or force-access fallback.
Lease released; baseline configuration unchanged, no new runtime qualification.
Evidence: `evidence/rpu-hardware-2026-10-23`; raw SHA-256
`aaa6e539cb08e5df8ff72137edddb0375f1480a9d96cf762dec26847c15866dd`.
Four offline unit tests PASS, including execution of the real Tcl with mocked
read-only commands and rejection of incorrect/incomplete/duplicate capture frames.
RPU cache state, outstanding transactions and ownership remain NOT_PROVEN;
full DDR destructive testing remains NOT_ADMITTED. Next audit active PS peripheral
DMA sources and bind quiescence observations to the actual diagnostic window.


## 2026-10-23 — RPU register observation plan (offline)

Added a seven-register RPU/CRL read allowlist checked against the actual AMD PMU
source headers: global mode, both R5 configuration/status registers, R5 clock
control and LPD reset control. Header SHA-256 values and exact addresses are in
`evidence/rpu-plan-2026-10-23/read-plan.json`. No hardware access in this step.
Three decoder tests PASS; changed address, changed mask and duplicate-definition
negative controls reject the plan. Raw active-low fields stay explicitly named;
no inference of cache state, transaction drain or DDR write-test admission.
Next: integrate this fixed plan into a bounded, source-pinned read-only DAP wrapper
under the shared Genesys lease. Actual RPU fields remain NOT_RUN.

## CSU status and core metadata live capture complete —2026-10-23

Vendor BSP-checked source/destination STS addresses0xffc80008/0xffc80808,
fields busy/outstanding/FIFO/unacknowledged-done, no SIZE/trigger/interrupt
acknowledgement writes. Fixed Tcl performs4STS reads plus six exact-cable
core metadata queries. Leased wrapper defaults offline, pins plan/vendor/helper
sources before and under lease,45s bounded process group, partial timeout log.
Parser requires complete ordered4-row frame and exact six-core metadata rows.
Four decoder/Tcl/strict-parser controls and actual preflight PASS.
Evidence/pins: `evidence/csu-core-plan-2026-10-23`.

Physical read-only capture COMPLETE: source/destination STS0 in both samples,
busy/outstanding/FIFO/done all0. A53#0/#1 metadata Running; A53#2/#3 Power On
Reset. R5#0 label Halted and R5#1 Lock Step Mode, but suspended0; these labels
are NOT positive halted/reset/cache ownership. All core ownership stays unknown.
Raw provenance: `evidence/csu-core-hardware-2026-10-23`. No stop/reset/force
access/UART/network/register writes or error clears. Lease released, baseline
configuration unchanged; no fresh runtime/network requalification claimed.

Next offline RPU lockstep/reset/clock register allowlist and PS peripheral
DMA activity review, then positive observations inside the actual diagnostic
window. Momentary CSU/ZDMA status and debugger labels cannot authorize DDR
destructive writes or establish PL HP0 drain. No Si/SD/flash/OTP/Kasli changes.


## Read-only live ZDMA64-read capture complete —2026-10-23

New wrapper defaults offline, pins register plan/vendor inputs/execution helpers,
rechecks under shared Genesys lease and enforces45s process-group bound. Fixed
Tcl reads only CH_STS/CH_CTRL2 for16channels twice via exact-cable PSU/AP0.
No stop/reset/UART/network/register writes, ISR clears or force-access mode.
Parser requires exact64ordered unique address/name/channel/sample rows within
one complete frame. Timeout retains partial raw log and releases lease.
Five Tcl/parser/stale-pin/timeout controls PASS; actual preflight PASS.
Evidence/pins: `evidence/zdma-capture-plan-2026-10-23`.

Physical capture COMPLETE under shared lease: all16channels CH_STS=0 and
CTRL2=0 in both samples. No hardware configuration change or baseline reset;
lease released. No fresh Ethernet/runtime test was performed or claimed.
Raw64reads and provenance: `evidence/zdma-status-hardware-2026-10-23`.
Enclosing capture marks hardware=true; pure decoder hardware=false intentionally.
Quiet fields do not establish transaction-owner exclusivity, PL HP0 drain,
secondary-core/PMU/CSU/GEM/SD ownership or destructive DDR admission.

Next offline extend reviewed status inventory to CSU DMA and relevant PS
peripheral masters, plus positive secondary/R5 state capture. Bind future
observations to the diagnostic window rather than assuming this running-runtime
snapshot applies after a later reset. No Si/SD/flash/OTP/Kasli changes.


## Reset source audit and32-register ZDMA read plan —2026-10-23

Offline audit pins actual reset/boot/prepare/gateware/generated-FSBL sources.
Bootstrap does PS system reset before PMU/FSBL; FSBL can call generated PL
isolation/removal/reset operations when PL DONE; normal preparation calls PL
reset configuration again after bitstream load. Sys-domain reset derives from
negated PS pl_resetn0. Generated reset helper mentions GPIO Bank5/EMIO; the
complete exported wiring and HP0 transaction-owner reset timing are not yet
proven. Do not equate logical reset/status0 with drained AXI ownership. Existing
bootstrap catch-stop loops are not positive admission of all secondary cores.

`plan_zdma_snapshot.py` verifies all16canonical channel bases and vendor header
offsets/masks; emits32CH_STS/CH_CTRL2 reads only. No ISR/descriptor/interrupt
registers or writes. Decoder requires two exact complete32-bit observations;
busy/paused/error/enabled/reset-like control or changing state is not quiet.
Even all quiet fields stay NOT_OWNERSHIP/destructive_test_allowed=false.
Four source-drift/allowlist/decoder controls PASS, actual BSP plan generated.
Evidence: `evidence/zdma-reset-audit-2026-10-23`.

No HW/JTAG/UART/network/reset operations. Next implement a bounded shared-lease
read-only snapshot wrapper with exact address allowlist and raw provenance, then
review actual PL reset wiring/HP0 semantics and expand CSU/peripheral/core
ownership independently. No complete DDR write-test admission from this plan.
Normal baseline remains last validated192.168.2.3.


## Actual RTL DMA drain simulation and reset counterexample —2026-10-23

24normal-completion scenarios PASS with exact build-pinned clean Migen44e5627/
ARTIQ1461cf9/MiSoC8a909c8/LiteX8c01073 imports. Independent accepted AR/RLAST
monitor shows zero outstanding bursts at completed status0, peak13;2628R and
12300AR stalled cycles. OKAY/SLVERR, response/CRI delays and trigger0/1 covered.
SLVERR still drains: bus-error status must be checked separately. Finite
simulation, not formal proof or current bitstream/reset qualification.

Negative actual-RTL ResetInserter test CONFIRMS COUNTEREXAMPLE: isolated PL reset
returns IDLE while2accepted PS-side bursts remain outstanding. This does not
claim actual board reset ordering is wrong, but rules out IDLE-alone admission
after unknown reset ownership. Source hashes/revisions/raw per-case metrics:
`evidence/dma-drain-model-2026-10-23`; reproducer/requirements:
`diagnostics/ddr/DMA_DRAIN.md`. No production gateware modifications or HW access.

Next audit actual PS/PL/HP0 reset sequence and make read-only PS-master/core
status allowlist. Preserve trained DDR and establish all reset/transaction
owners before destructive-test admission. Last normal baseline192.168.2.3.


## DDR-master static inventory and DMA trigger audit —2026-10-22

`audit_ddr_masters.py` reads the single PS module's direct PARAMETERS container
in the selected pinned XSA/HWH, not conditional source Tcl or bus-interface
parameters. It rejects missing/duplicate PS/required nonboolean ports. Optional
preset/QoS entries can omit VALUE without pretending a missing required port is
disabled. Four schema/port controls and actual XSA inventory PASS. No HW access.
Evidence: `evidence/ddr-master-audit-2026-10-22`. XSA5444a2b1... matches earlier
FSBL build input; this alone does not identify the currently restored PL image.

Configured M_AXI_GP0 and S_AXI_GP2 enabled; other inspected GP/ACE/ACP disabled.
Gateware wires GP2/HP0 FPD to RTIO DMA AXIReader. XSA USE_ADMA/GDMA=0 is not
live reset/idle proof. ENET0/SD1/QSPI enabled (plus non-DMA peripherals); every
PS memory-master group remains runtime ownership NOT_PROVEN. A53 secondary/R5
positive parked/reset checks and active PMU firmware audit remain required.

DMA source audit: inflight_cnt counts accepted AR bursts minus accepted final
R beats, internal rather than separate CSR. DMA.enable is CSR trigger; every
write event, INCLUDING ZERO, can start playback. Do not write0 as a stop action.
FSM waits FLUSH/WAIT_EOP/WAIT_CRI_MASTER before IDLE; readable enable.w defaults
zero in IDLE. Next model the complete IDLE/EOP/no-outstanding invariant and
reset/flow-control/error cases before accepting that status as bus-drain proof
or deciding whether additional instrumentation is necessary. No claim that
absence of a dedicated counter CSR makes proof impossible. Bind the eventual
rule to exact loaded source/bitstream and prevent new trigger writers.

Inventory never admits destructive DDR tests. Next offline DMA completion model
and reviewed read-only PS/secondary-core status allowlist. Existing normal
runtime remains at last validated192.168.2.3; no UART/JTAG/network/reset/Si/SD/
flash/OTP/Kasli activity in this checkpoint.


## Deliberate EL3 BRK hardware and restoration PASS —2026-10-22

Bounded shared Genesys lease88.522s, observer_probe=brk. Exact pinned image,
trained FSBL entry and vector readback checked; original DAIF0x2c0 preserved.
Physical BRK0x53 reached current-EL-SPx synchronous slot4 and fault terminal
0xfffc8878. x15f3/CurrentEL12/ESR0xf2000053/ELR0xfffc884c/SPSR0x600002cd
match verifier. Handler DAIF0x3c0 retained as raw exception-entry state. FAR raw
not interpreted as a BRK memory address. Dedicated result is expected fault,
never normal observer completion. No eret or reuse of faulted core.

Mandatory normal restoration plus physical TTL/CoreDMA/analyzer/MonInj/Ethernet
PASS192.168.2.3; shared lease released. Evidence and both manifest bindings:
`evidence/el3-brk-hardware-2026-10-22`. Pure parser hardware flag stays false;
enclosing raw logs/lease/manifest summary establishes physical provenance.
No DDR patterns/alias/stress test or Kasli/Si/SD/flash/OTP writes. This proves
only the deliberate synchronous exception path, not asynchronous SError.

Next offline inventory of remaining A53/R5 cores, active PMU firmware, PS DMA/
peripheral and PL DDR masters, with pinned source/configuration evidence and
explicit read-only status/reset/ownership checks before any destructive DDR
admission. CPU0 OCM layout/cache/exception evidence does not substitute for
exclusive ownership of the low/high DDR windows.


## Deliberate BRK verifier and lifecycle mode offline PASS —2026-10-22

Explicit exception_brk manifest flag requires exception_observer=true, excludes
metadata/control modes, selects --exception-brk and the already checked
exception-aware image. Original normal mode still treats every exception as
failure. Tcl loader raises typed OBSERVER/FAULT_CAPTURED only at fault terminal.
BRK dispatcher accepts that transport outcome only, then Python independently
requires exact complete unique capture: slot4/current-EL-SPx synchronous vector,
x15f3/EL3, ESR0xf2000053 for BRK0x53, ELR0xfffc884c, faultPC0xfffc8878,
armedVBAR0xfffc8000 and saved EL3h/DAIF matching original state. FAR retained
raw without a valid BRK address claim. No retry/eret/faulted-core reuse.

Verifier returns EXPECTED_BRK_CAPTURE_RESTORE_REQUIRED, never normal observation
PASS. Parent may qualify this deliberate test only after mandatory complete
normal restoration/debug/Ethernet; it records observer_probe and observer
manifest SHA separately from runtime artifact manifest. Expected capture cannot
waive restore failure. Unknown exception, untyped Tcl error, wrong syndrome/ELR/
vector/PSTATE or missing/duplicate result remains FAIL. New verifier is pinned.

Four new BRK groups plus4integration regressions PASS, including all wrong-fault
fields, duplicate/normal/incomplete result rejection, actual Tcl dispatch and
failed-restoration refusal;4loader controls PASS. Real artifact/script preflight
PASS, no hardware in this checkpoint. Evidence/manifests:
`evidence/el3-brk-integration-2026-10-22`. Next one bounded deliberate-BRK window
under shared lease with full baseline restoration. This will validate a
synchronous exception path only, not asynchronous SError or DDR integrity.


## Exception-aware EL3 normal execution hardware PASS —2026-10-22

Bounded resume-trace window91.308s under shared Genesys lease PASS.
Post-FSBL training preserved; OCM-only2172B observer loaded, VBAR_EL3 written/
read back before continue, original A unmasked retained (DAIF0x2c0). Ten backend
samples suspended=0, then checked halt at0xfffc8834 withx0=12/x9=0xfffc8800/
x15=0x33; complete normal snapshot PASS. Original20ms no-progress FAIL retained;
this does not conclusively explain its root cause.

Live CPU0 SCTLR snapshots: EL3=0xc00818, EL2=0x30c50838, EL1=0xc52838;
M/C/I all0 in each. CPU0-only observation, not other-core cache or DMA-master
quiescence. No DDR pattern access/test. No deliberate BRK or asynchronous
SError delivery tested; vector installation plus normal execution is not fault
handling qualification. Next explicit bounded BRK-test verifier and restoration
controls before physical deliberate-exception validation.

Mandatory normal restoration/physical TTL/CoreDMA/analyzer/MonInj/Ethernet PASS
192.168.2.3; shared lease released. No Kasli/Si/SD/flash/OTP writes. Evidence:
`evidence/el3-resume-trace-hardware-2026-10-22`, raw compressed logs with original
hashes retained. Existing full-DDR/cache/master ownership requirements stay open.


## First exception-aware observer hardware FAIL; restoration PASS —2026-10-22

Shared Genesys lease87.366s. FSBL terminal/EL3/cache checks and synchronized
2172B OCM download passed; VBAR_EL3 write/readback passed before con, A unchanged.
After20ms host delay and checked stop, PC remained0xfffc8800 (entry), registers
did not show normal/fault marker. Execution NOT_ESTABLISHED, candidate FAIL.
Do not infer a cause, successful exception handling or a memory fault from this.
Full normal restoration/physical TTL/CoreDMA/analyzer/MonInj/Ethernet PASS
192.168.2.3; shared lease released. No DDR test/Kasli/Si/SD/flash/OTP writes.
Evidence: `evidence/el3-exception-observer-hardware-2026-10-22`.

Installed XSDB con source invokes resume-mode0; default does not block until
execution/stop. A short host delay is insufficient evidence of actual progress.
Prepared bounded10x100ms backend state trace with exact target identity and
suspended-state presence checks, then positive halt and unchanged terminal/
register verdict. This is diagnostic instrumentation, not a proven fix. Four
loader models plus4integration tests PASS; fresh pinned artifact preflight PASS.
Next one bounded trace window to distinguish resume behavior; preserve original
FAIL. No step/forced PC/cache-sync bypass/extra post-training reset introduced.


## Exception observer integrated with mandatory restoration —2026-10-22

The existing trained observer parent now accepts a separately pinned manifest
with exception_observer=true. Modes remain mutually exclusive; exact exception
image gate replaces the legacy64-byte image gate only in this new mode. New
loader/checker and inherited-lease helper are mandatory hashed dependencies.
Parent repeats pins under the shared lease, child requires inherited lease and
checks image/storage before UART/reset. Existing bounded lifecycle always
restores the normal runtime and physical debug/Ethernet tests after success,
failure, interrupt or timeout. No exception fault becomes normal observation PASS.

Tcl dispatch installs and reads VBAR before continue without changing DAIF;
normal completion parser requires exact terminal, armed-vector marker and unique
complete register set. Fault marker/wrong entry/missing/duplicate result rejects.
Four new integration groups PASS: complete real Tcl dispatch model, fault decode
and restoration, malformed/duplicate results, real-artifact preflight with
stale/missing pins and mixed-mode rejection. Six lifecycle regressions and five
legacy observer models PASS. Final actual pinned artifact/script preflight PASS.
Hardware, real VBAR write/readback and fault handling remain NOT_RUN. Evidence:
`evidence/el3-exception-integration-2026-10-22`.

Offline command (default, no hardware):
```sh
python3 scripts/test_candidate_runtime_hw.py \
  --manifest evidence/trained-observer-integration-2026-10-22/runtime-inputs.json \
  --trained-observer-manifest evidence/el3-exception-integration-2026-10-22/inputs.json \
  --output /path/to/fresh-output
```
Next review current coordination/storage/server/UART, then one bounded normal
exception-aware observation with --execute/--server/--port/--interface. Full
restoration is mandatory. Deliberate BRK is not exposed by this parent mode;
future separate verifier must qualify a matching deliberate fault without
converting arbitrary exceptions into success. No DDR test/Si/SD/flash/OTP/Kasli
changes in this checkpoint; baseline remains last validated192.168.2.3.


## Exception-aware observer loader modeled offline —2026-10-22

New library `load_el3_exception_observer.tcl` requires parent's shared lease,
selected/halted CPU0, pinned ELF and FSBL terminal. No automatic connect/reset.
Two identical raw states required: EL3h, M/C/I clear, D/I/F already masked,
CPU0 affinity. A is preserved as observed; this separate policy requires verified
exception vectors before continue and does not change old observer admission.
Records oldVBAR/PSTATE, uses normal synchronized download, checks entry PC and
unchanged PSTATE/SCTLR/affinity, writes sys12vbar_el3 and verifies twice.
Any failed readback aborts before continue. No cache-sync bypass, DAIF write,
pending-fault clearing, DDR data access or reset after training.

Normal entry and deliberate BRK entry supported separately. After bounded
execution/positive halt, captures success/fault registers. Fault terminal always
throws EXCEPTION_CAPTURED, including deliberate BRK; parent must retain raw fault
and restore. A future explicit fault-test verifier may qualify the expected BRK
only; this library never reports fault as normal observer success. No eret/reuse.

Four Tcl model groups PASS: normal A-preservation/vector ordering, bad VBAR
readback/no-continue, deliberate exception/fault-register capture/no-normal-PASS,
wrongEL/cache/masks/terminal rejected before download. Evidence:
`evidence/el3-exception-loader-2026-10-22`. Installed XSDB rwr source path/value
semantics reviewed; real VBAR writes/readback/exception behavior NOT_RUN.
Next integrate separately pinned child with existing mandatory-restoration
lifecycle, verify ELF and loader hashes before/under lease, model failure cleanup
and expected-BRK validation before bounded hardware qualification. No HW this
checkpoint; normal runtime remains at last validated192.168.2.3 baseline.


## Exception-aware EL3 observer built offline —2026-10-22

Separate `diagnostics/ddr/el3_exception_observer` image:2172RX-only bytes
at0xfffc8000, entry0xfffc8800. Sixteen128-byte vector slots record slot inx14
and branch to a common EL3-checking fault terminal. Fault captures CurrentELx16,
ESR_EL3x17,FAR_EL3x18,ELR_EL3x19,SPSR_EL3x20,DAIFx21; x15=0xf3,
PC0xfffc8878. FAR/ESR validity depends on exception class; raw values do not
imply a valid fault address for every exception. No eret/retry/fault clearing.
Normal entry preserves DAIF and captures original fields, successx15=0x33/
PC0xfffc8834. Separate deliberate BRK0x53 entry0xfffc8840 for later controlled
synchronous fault validation; normal entry never reaches it. No data memory/
stack/UART/cache/control writes in the executable.

Debugger loader must install/read back VBAR_EL3=0xfffc8000 while positively
halted BEFORE any continue, recording old VBAR and original PSTATE. This is a
future explicit control-register write, not implemented/admitted here. Changing
VBAR after starting would leave an unsafe exception window. No silent masking A
or reliance on partially overwritten FSBL vectors is allowed. Any fault terminal
must FAIL the observation and force full baseline restoration, never PASS.

Exact payload/layout gate and3tests PASS: all16vector branches reach handler,
vector/opcode/BRK drift rejected, injected masking/store/writable segment rejected.
Initial ELF load extended to0xfffc0000 through linker headers; checker rejected
it. Fresh v2 uses explicit PHDRS and passes exact0xfffc8000..0xfffc887c extent.
Evidence and rejected initial layout: `evidence/el3-exception-observer-build-2026-10-22`.
No hardware access; existing observer/mask admission remains unchanged.
Next implement separately pinned loader policy with VBAR readback/EL3/raw-state
checks and modeled failure paths before any bounded normal/fault-probe HW run.
This does not prove asynchronous SError delivery, master quiescence or DDR integrity.


## Post-FSBL live EL3 control observation PASS —2026-10-22

Explicit XSDB paths now used (sys 1 sctlr_el3/sys 0 mpidr_el1, GP rN). Live
cpsr supplies AArch64 EL/DAIF; only EL3t/h accepted before privileged reads.
Separate controls-only path reads two identical states without applying or
waiving execution admission. Nine collector/composition tests and six existing
lifecycle controls PASS; observed unmasked A is returned, execution still rejects.

Hardware shared lease89.255s PASS: CPU0 pc0xfffc0bf8, CurrentEL12,
SCTLR_EL30xc00818 with M/C/I all0; DAIF0x2c0, cpsr0x600002cd,
MPIDR0x80000000. No observer download/execution or DDR test. Mandatory normal
restoration/physical TTL/CoreDMA/analyzer/MonInj/Ethernet PASS192.168.2.3; lease
released. No Kasli device/Si/SD/flash/OTP writes. Evidence:
`evidence/fsbl-controls-hardware-2026-10-22`, pins fsbl-controls-plan-2026-10-22.

Storage gate initially rejected~387MiB before HW. Own completed Oct8Kasli
master build moved byte/mode/link-verified to root, original path retained;
shared free1943453696B at admission. Full inventory retained with evidence.
No installed toolchain/source/other-project cleanup.

Observer remains NOT_ADMITTED because A is unmasked. Next offline design
exception-aware OCM observation with explicit fault reporting and reviewed entry
policy; do not hide pending faults by blindly masking A or weakening the gate.
Other-core/R5/PL/PS-DMA ownership and lower-EL cache proof still pending; this
CPU0 snapshot does not authorize destructive DDR testing.


## FSBL system-register paths captured; mask gate remains closed —2026-10-22

All16sys child definition groups captured under shared Genesys lease, status
and mandatory normal restoration PASS. Physical TTL/CoreDMA/analyzer/MonInj/
Ethernet PASS192.168.2.3. No observer/DDR test/Kasli/Si/SD/flash/OTP writes.
Paths now evidenced: sys 1 sctlr_el3, sys 0 mpidr_el1; GP registers r0..r30.
CurrentEL/DAIF are not separately named in these definitions. Evidence:
`evidence/fsbl-sys-children-hardware-2026-10-22`. Lease released.

New pure supplied-data PSTATE decoder accepts only valid AArch64 modes. Three
test groups cover all32mode encodings, all16DAIF combinations and malformed
values. Captured debug cpsr0x600002cd decodes EL3h, DAIF0x2c0: A unmasked,
D/I/F masked. The existing all-four-mask observer gate therefore remains closed;
no control writes or weakened gate were applied. No live SCTLR capture yet.
Field reference: ARM-software/u-boot arch/arm/include/asm/system.h, SPSR_EL_*
and SPSR_EXCEPTION_MASK definitions:
https://github.com/ARM-software/u-boot/blob/master/arch/arm/include/asm/system.h
Saved SPSR_EL3 is not substituted for live debug CPSR/PSTATE.

Next implement reviewed explicit backend paths and PSTATE decoding in the
collector, with offline tests; then read-only control-state capture. Resolve
entry exception policy explicitly before any observer execution. Destructive
DDR tests still require cache/master ownership and remain NOT_ADMITTED.


## FSBL sys-root/cpsr metadata hardware PASS —2026-10-22

Initial storage admission rejected478MiB before HW. Four completed own route/
Ethernet builds relocated with full inventory verification and original-path
symlinks; no other project/toolchain deletions. Admitted free space798588928B.
Bounded shared lease86.997s: FSBL terminal sys-root metadata/cpsr capture PASS,
normal restore/TTL/CoreDMA/analyzer/MonInj/Ethernet PASS192.168.2.3. Shared lease
released; no observer/DDR test/Kasli/Si/SD/flash/OTP writes.

Backend sys root has numeric children0..15; raw cpsr1610613453 (0x600002cd).
No speculative field decoding or system-register name substitution used.
Evidence/inventories: `evidence/fsbl-sys-definitions-hardware-2026-10-22`.
Next capture definitions of all16advertised sys children in the same bounded
metadata mode; new pins/artifact preflight and four Tcl controls PASS. Unknown
register mapping still blocks observer admission, not normal runtime operation.


## FSBL root register metadata hardware PASS —2026-10-22

Definitions-only window85.652s under shared Genesys lease PASS, with normal
restoration/physical TTL/CoreDMA/analyzer/MonInj/Ethernet PASS192.168.2.3.
Post-FSBL stopped terminal exposes r0..r30,sp,pc,cpsr plus sys group. This
differs from the running AArch32 view, but supplies no live EL/cache proof.
No observer download/execution or DDR test; no Kasli/Si/SD/flash/OTP changes.
Evidence: `evidence/fsbl-definitions-hardware-2026-10-22`; original currentel
FAIL retained. Lease released.

Prepared expanded definitions-only capture: `rrd -defs sys` plus raw cpsr.
No field interpretation/alias guessing. Four Tcl model controls PASS, actual
artifact/script-pin preflight PASS. New next-sys-definitions-inputs manifest
is separate from historical proof. Next bounded metadata window, then review
backend system-register paths before observer admission.


## Backend register definitions and FSBL-only metadata mode —2026-10-22

Read-only XSDB metadata capture under shared Genesys lease PASS, no stop/reset/
download/memory/register writes. Current running-target view exposes AArch32
r0..r12/cpsr/cp15, not currentel. This is not the post-FSBL EL3 view; do not
substitute its names or infer current EL/cache state from metadata. Runtime
left unchanged; no network test needed for this metadata-only observation.
Evidence: `evidence/a53-register-definitions-2026-10-22`.

New explicit definitions_only manifest mode uses existing PMU/FSBL lifecycle,
positively halts CPU0 at selected ELF terminal, reads `rrd -defs`, returns
without observer download/continue and always restores baseline. Four Tcl-model
groups PASS including proof that definitions-only never downloads. New pinned
manifest/preflight prepared; post-FSBL metadata hardware NOT_RUN. Next one
bounded definitions-only window, then review actual PSTATE/system-register
paths and test decoder before re-enabling observer execution. Original FAIL
and admission rules remain intact; no automatic alias guessing or cache bypass.


## First trained-observer HW attempt FAIL; restoration PASS —2026-10-22

Initial storage admission blocked before HW (shared45MiB). Eight own completed
Oct7/8builds relocated to root with29568entries byte/mode/link verified, old
paths retained; three relocation controls PASS. Shared free space749752320B
at admitted window. Evidence: `evidence/older-build-relocation-2026-10-22`.

Bounded shared Genesys lease86.724s: PMU/FSBL and halt reached collector, but
XSDB returned `no register match: currentel`. Attempt FAIL before observer
download; no observer execution or DDR test. No fallback/cache bypass used.
Normal restore/physical TTL/CoreDMA/analyzer/MonInj/Ethernet PASS192.168.2.3;
lease released. No Kasli/Si/SD/flash/OTP writes. Raw evidence and failure retained:
`evidence/trained-observer-hardware-2026-10-22`. Next inspect backend register
definitions and explicitly map live PSTATE/EL fields, test offline then re-pin
before another bounded attempt. Existing hardware entry state remains unproven.


## Trained observer integrated, offline preflight PASS —2026-10-22

Candidate wrapper now accepts `--trained-observer-manifest` as an exclusive
observation mode. It pins observer ELF/FSBL symbols and execution/restoration
scripts, verifies inputs before and under the shared lease, and always runs
normal baseline restoration/debug/Ethernet through the existing lifecycle.
Child requires inherited lease and storage admission, resets once before
PMU/FSBL, waits bounded UART completion, then positively halts CPU0 and checks
its terminal twice. No reset follows training. Standard XSDB download retains
cache synchronization, checks entry PC, runs the64-byte observer and halts for
terminal/register validation. Missing backend register names or any unexpected
state fail; no cache-sync bypass or register-name fallback. No DDR test writes.

Three new model groups and six lifecycle regression groups PASS. Actual artifact
and script-pin preflight PASS without hardware access. No observer hardware
run or trained handoff state is claimed. Evidence/manifests:
`evidence/trained-observer-integration-2026-10-22`. Historical SPD v2 execution
pins deliberately remain unchanged; use the new observer manifest for this mode.

Offline reproducer (omit --execute):
```sh
python3 scripts/test_candidate_runtime_hw.py \
  --manifest evidence/trained-observer-integration-2026-10-22/runtime-inputs.json \
  --trained-observer-manifest evidence/trained-observer-integration-2026-10-22/observer-inputs.json \
  --output /path/to/fresh-preflight
```
Next review script pins and current HW allocation/storage, then one bounded
`--execute --server SERVER --port UART --interface NIC` observation/restoration
window. Backend currentel/DAIF names and live post-FSBL masks remain unqualified;
refusal means retain failure evidence and restore, not force admission.


## XSDB entry collector library offline PASS —2026-10-22

`collect_fsbl_entry.tcl` reads two identical snapshots of uniquely current,
halted Genesys CPU0 at the selected FSBL terminal. Checks CurrentEL before
EL3 register reads, cache/MMU/masks/core-affinity before returning. No connect,
stop, reset, target-selection, download or continue operation is in this library.
Parent must provide the shared lease and positive terminal halt. XSDB2025.2
source confirms `rrd -nvlist` name/hex-value dictionary format; actual backend
register availability remains untested and missing names fail closed.
Three Tcl-host test groups PASS including nine rejected states and wrong-EL
privileged-read exclusion. Evidence: `evidence/fsbl-entry-collector-2026-10-22`.
No hardware access or baseline changes. Next compose this library with trained
FSBL boot/checked halt and observer download in mandatory-restoration lifecycle;
this component alone neither loads the observer nor authorizes DDR writes.


## FSBL terminal entry validation offline —2026-10-22

`check_fsbl_observer_entry.py` binds a unique XFsbl_Loop symbol to actual
AArch64 ELF executable bytes (exact WFE/back-branch). Real diagnostic FSBL
terminal0xfffc0bf4/0xfffc0bf8 verified offline; hash retained in descriptor.
Supplied-capture validation requires two identical CPU0/cable/suspended samples,
EL3, masked DAIF and SCTLR_EL3 M/C/I clear. It rejects wrong image, state drift,
wrong EL/target, cache/MMU enabled, missing masks and malformed fields. Three
test methods PASS (synthetic observations); no physical observations supplied.
Evidence: `evidence/fsbl-observer-entry-2026-10-22`. No hardware accessed.
This checker does not establish provenance, lease, other-master inactivity or
DDR write authorization. Next implement bounded XSDB collection/observer load
inside the existing mandatory-restoration lifecycle; do not reset after training.


## Register-only EL3 observer built offline —2026-10-22

Separate `diagnostics/ddr/el3_observer` image builds with Arm GNU13.2.Rel1.
Exactly64RX bytes at0xfffc0000; no stack/data/BSS, memory loads/stores, UART,
cache operations or control-register writes. CurrentEL checked before EL3 reads.
At terminal PC0xfffc0034, x0=CurrentEL, x1=SCTLR_EL3, x2=SCR_EL3,
x3=SCTLR_EL2, x4=SCTLR_EL1, x5=HCR_EL2, x6=DAIF, x7=MPIDR_EL1,
x8=entrySP, x9=entryPC, x15=0x33. WrongEL branches to0xfffc003c with
x15=0xee; other captured fields invalid. Interrupt state is observed, unchanged;
loader must establish masked entry before execution. Unexpected faults are not
handled by this tiny observer and must fail the bounded parent lifecycle.

The contract's initial UART observation is narrowed to debugger register reads:
this avoids UART/MMIO/data-mapping assumptions and records values without memory
writes. Exact instruction-word gate validates all16instructions/branches and
single RX segment. Three tests PASS: accepted image, injected store rejection,
layout/permission/entry mutations rejected. Evidence:
`evidence/el3-register-observer-build-2026-10-22`. Static proof only, HW NOT_RUN.
Next implement bounded trained-FSBL terminal-PC/EL/cache admission and read-only
observer loading/capture with mandatory normal restoration. No DDR test admitted.


## Trained-DDR handoff source audit —2026-10-22

Pinned generated FSBL handoff/exit/cache sources and OCM startup/loader reviewed.
FSBL disables data cache, exit masks EL3 M/C/I, but UART completion precedes
assembly exit. Current OCM startup re-enables EL3 C/I (0x1006), and cold loader
skips DDR training. Neither can be reused unchanged as the DDR tester. FSBL
also conditionally removes PL isolation when DONE is present: PL master
quiescence cannot be inferred from no new bitstream. No hardware accessed.
Source hashes/line anchors: `evidence/trained-ddr-handoff-audit-2026-10-22`.
Concrete observer-first contract: `diagnostics/ddr/TRAINED_OCM_HANDOFF.md`.
Next implement stackless EL3 entry observation and layout verification, with no
DDR loads/stores; trained handoff and destructive testing remain NOT_RUN.


## Sparse DDR alias plan prepared offline —2026-10-22

`scripts/plan_ddr_alias_probes.py --output /path/to/fresh-plan.json` enumerates
64-byte probes at logical address-bit offsets6..31 plus low/high boundaries.
Logical capacity offsets map explicitly into `[0,0x80000000)` and
`[0x800000000,0x880000000)`; no probe touches the intervening MMIO gap.
Distinct tags must be written across all probes before any verification, then
repeated with complements: an immediate write/read of each location would miss
aliasing. These are sparse logical-address checks, not full DRAM wiring coverage
or an integrity/stress test. Three boundary/bit-coverage/rejection controls PASS.
Evidence: `evidence/ddr-alias-plan-2026-10-22`. No hardware accessed.

Execution remains NOT_ADMITTED. The existing cold OCM loader skips DDR training
and cannot be reused unchanged. Next prepare a trained-DDR OCM handoff with
explicit EL3/EL1 cache policy and other-core/PS-DMA/PL-master ownership evidence.
Physical SPD and controller agreement do not substitute for these conditions.
Normal runtime remains at the last validated192.168.2.3 baseline.


### Complete diagnostic FSBL SPD/runtime window PASS —2026-10-22

The v2 pinned candidate completed under the shared Genesys lease (138.067s),
with storage admission before reset. Physical SPD base bytes exactly repeat the
first capture: SHA256 ab0343bdadbb16c6dbf91e7066817f67fcaaae28ec03be36c088e5481fb2bf83,
stored/computed CRC 0x2e87, reported 4GiB/one rank/64-bit bus/x16 devices.
Candidate and restored normal runtime both passed physical TTL/CoreDMA, standard
analyzer/MonInj clients, analyzer ring wrap, 20/20 ICMP and five byte-exact TCP
echo connections. Normal runtime restored at192.168.2.3; lease released.
Evidence: `evidence/fsbl-spd-complete-hardware-2026-10-22` (raw logs compressed;
summary records original raw hashes). Earlier disk-full FAIL remains preserved.
This validates the diagnostic FSBL handoff, not full DDR integrity, high-window
alias freedom or a promoted boot release. No Kasli/Si/SD/flash/OTP writes.
Next offline work: define trained-DDR OCM handoff, cache/master ownership and
explicit disjoint low/high test intervals before destructive-test admission.



## Own build relocation restores storage admission —2026-10-22

Six completed builds relocated byte/mode/link-verified (22517entries), original
paths retained by symlink. Normal/diagnostic artifact preflights and current
512MiB/inode storage gate PASS; shared free space about604MiB at measurement.
No HW access. Evidence: `evidence/completed-build-relocation-2026-10-22`.
Next bounded full diagnostic SPD/runtime/restoration window to close earlier
disk-full failure; every attempt still rechecks space and the shared lease.

## Storage gate blocks new HW until sufficient headroom —2026-10-22

Pre-reset byte/inode admission added to candidate wrapper and direct runtime
loader; checks launcher shared home/tmp as well as .Xil/output.14test methods
PASS; actual shared disk currently FAILs admission, no HW access. Evidence:
`evidence/hw-storage-admission-2026-10-22`. New SPD v2 pins/preflight retained.
Normal runtime remains restored192.168.2.3; continue safe own-build storage
relocation/inventory and offline DDR test planning.

## Physical SPD base CRC/geometry observed; normal recovery PASS —2026-10-22

Piotr FSBL UART yielded physical128B SPD, CRC2e87valid, reports4GiB/1rank/64bit/
x16 with geometry matching earlier DDRC snapshot. Initial load/restoration FAIL
from full shared disk retained. Own build relocated byte-verified; separate
normal restore/physical RTIO/debug/Ethernet PASS192.168.2.3. Evidence:
`evidence/fsbl-spd-capture-hardware-2026-10-22`. Diagnostic FSBL not promoted;
full DDR stress/alias/high-window tests remain NOT_RUN. Next pre-reset disk-space
admission, then DDR test ownership/window planning.

## SPD base CRC gate offline PASS —2026-10-22

Required base-block CRC checker integrated with geometry decoder/comparison.
Nine test methods PASS including1024single-bit corruptions; fixtures synthetic.
Evidence: `evidence/spd-base-crc-2026-10-22`. Physical SPD acquisition/CRC remains
NOT_RUN; route/device/GIC admission and linked bounded wrapper still open.

## SPD capture/restoration composition offline PASS —2026-10-22

Piotr/AMD-based SPD reader, bounded page operations and controller/callback
restore composed;14actual-AMD/register-model normal/fault cases PASS, AArch64
header compile PASS. Distinct restored versus outer-recovery-required failures.
Evidence: `evidence/spd-composed-session-2026-10-22`. No physical SPD/CRC/DDR
qualification yet; identity/GIC admission, CRC, linking and HW wrapper remain.
Normal ARTIQ baseline unchanged192.168.2.3.

## OCM EL1 observation physically PASS —2026-10-22

OCM image executed; UART PING/PONG, timer poll and timer IRQ PASS. EL1
SCTLR0xc52838: MMU/D-cache/I-cache OFF; PC/SP/vector within checked OCM layout.
DDR test NOT_RUN; no whole-system cache/master or physical capacity proof.
Normal ARTIQ restored192.168.2.3 with physical RTIO/debug/Ethernet PASS under
76.350s shared lease. Evidence: `evidence/ocm-observation-v7-hardware-2026-10-22`.
Next offline independent geometry/SPD and master/reset-state admission planning.

## OCM v6 unconfirmed initial halt / restoration PASS —2026-10-22

Initial core stop returned without positive suspended state; gate rejected.
System reset/OCM/MMU/cache/DDR test NOT_RUN. Full normal restore/physical RTIO/
debug/Ethernet PASS192.168.2.3, lease71.912s. Evidence:
`evidence/ocm-observation-v6-hardware-2026-10-22`. XSDB source confirms stop
wait may expire silently. V7 logs target identity and adds bounded positive-state
confirmation, preserving failure on missing/never-suspended state; offline PASS.

## OCM v5 CPU0 activation PASS / secondary admission FAIL —2026-10-22

Native CPU0 A64 reset and suspension PASS. CPU1 held in ordinary reset rejected
by POR-only gate; OCM download/execution/MMU/cache/DDR test NOT_RUN. Full normal
restore/physical RTIO/debug/Ethernet PASS192.168.2.3, lease77.911s. Evidence:
`evidence/ocm-observation-v5-hardware-2026-10-22`. V6 prepares exact repeated
ordinary-reset admission only for parked cores; CPU0 and L2 checks retained.

## OCM v4 system reset reached / L2 reset blocks load —2026-10-22

Initial parking/system reset completed; subsequent stop rejected APU L2 held in
reset. OCM execution/MMU/cache/DDR test NOT_RUN. Full normal restoration/physical
RTIO/debug/Ethernet PASS192.168.2.3, exclusive lease74.670s. Evidence:
`evidence/ocm-observation-v4-hardware-2026-10-22`. Piotr/AMD FSBL contains explicit
APU power/clock/reset handoff; selected PSU peripheral blocks do not. Next offline
review this complete existing sequence; no reset-error waiver.

## OCM v3 debugger-source failure / restoration PASS —2026-10-22

Initial core parking failed inside XSDB source-line lookup before system reset.
OCM execution/MMU/cache/DDR test NOT_RUN. Full normal restore/physical RTIO/debug/
Ethernet PASS192.168.2.3 under74.393s exclusive lease. Evidence:
`evidence/ocm-observation-v3-hardware-2026-10-22`. V4 disables only debugger
source-line presentation, preserving cache/protection/state checks;6offline
controls PASS, new manifest prepared. System-reset hypothesis not yet tested.

## OCM v2 download failure / restoration PASS —2026-10-22

Reset-state core admission now physically PASS. XSDB download subsequently FAIL
at0xfffc0000: cache flush/HCR/privileged PE mode unavailable. Diagnostic did not
execute; MMU/cache observation and DDR test NOT_RUN. Normal runtime restored
192.168.2.3, physical RTIO/debug and Ethernet PASS, exclusive lease72.713s.
Evidence: `evidence/ocm-observation-v2-hardware-2026-10-22`. Next offline review
known reset/boot-mode/AArch64 entry flow; no blind cache-sync bypass.

## OCM observation attempt / baseline restored —2026-10-22

OCM loader FAIL before download: one A53 core held in power-on-reset rejected
strict XSDB stop. MMU/cache observation and DDR test NOT_RUN. Mandatory normal
restoration, physical RTIO/debug and Ethernet PASS; runtime192.168.2.3. Exclusive
Genesys lease71.827s. Evidence: `evidence/ocm-observation-hardware-2026-10-22`.
Next explicit reset-state admission in loader, no blanket stop-error waiver.

## Current checkpoint — 2026-10-21

Local kernel upload/run, scalar RPC, TTL loopback, CoreDMA, analyzer and MonInj
have physical PASS evidence. KASLI04 SFP1 → Genesys now passes remote DIO,
native distributed DMA, fragmented lifecycle and link recovery. One controlled
active DMA underflow also passed, including exact exception reporting, blocked
post-fault state and restoration of both boards. No reuse after that fault was
attempted before restoration.

Full upstream integration, latest-image cold boot, extensive DDR stress and
remote clock phase/jitter/deterministic-latency qualification remain open.
See [current integration gaps](docs/INTEGRATION_GAPS.md) and
[KASLI04 reproducer](diagnostics/drtio/KASLI04.md). Later dated entries below
contain the detailed evidence. The following October 8 table is historical,
not the current aggregate status.

## Programmed DDR ADDRMAP decoded —2026-10-22

Captured controller map has16row/10column/2bank/1bank-group bits, single rank,
64-bit data bus and29continuous unique HIF bits: programmed4GiB. Matches total
SDT configured size. Three ADDRMAP and two decoder tests PASS. Evidence:
`evidence/ddr-addrmap-2026-10-22/`. Offline inversion only; fitted SPD capacity,
CPU high-window remapping, alias freedom and full DDR integrity remain unproven.
No writes or new hardware access; destructive testing remains disabled.

## Read-only live DDR controller capture —2026-10-22

14DDRC configuration registers read under Genesys lease: DDR4, one active rank,
x16 devices, full bus-width proportion, ECC mode0; raw ADDRMAP0..11 retained.
No CPU stop/reset/register or DDR writes. Lease released/reacquirechecked,
normal runtime unchanged. Evidence: `evidence/ddrc-snapshot-2026-10-22/`.
Physical capacity/high-bank decoding and full-range memory integrity remain
unproven; no destructive interval has been authorized from this capture.

## DDR qualification map audit —2026-10-22

Offline SDT/ELF inventory identifies configured low2GiB and high2GiB windows,
keeps their address gap, and records CPU0/CPU1 load/BSS ranges. Fitted DDR
capacity remains unverified; no destructive interval is authorized by the map.
Two parser controls PASS. Existing physical DDR evidence remains128KiB scratch
plus runtime workloads, not a full-range test. See `docs/DDR_QUALIFICATION.md`
and `evidence/ddr-map-audit-2026-10-22/inventory.json`. No hardware changes.

## Read-only kernel_state hardware checkpoint —2026-10-22

New CPU0 reports idle→waiting-rpc→restart-required during a controlled RPC fault.
Expected method verified, DAP terminal event PASS. Old-baseline restore and
physical TTL/DMA/debug/Ethernet PASS at192.168.2.3; lease139.925s released.
Evidence: `evidence/kernel-health-hardware-2026-10-22/`.
No default-image promotion, automatic recovery or clean-unwind claim. Other
health states remain unit/C-harness tested. No Kasli/Si/SD/flash/OTP writes.

## CPU1 terminal cancellation path observed —2026-10-22

Read-only DAP after malformed RPC confirms command5, terminal event7/sequence49
and exact `RPC reply command invalid` message. CPU1 reached fail-stop; this
closes the narrow terminal-path observation gap, not clean unwind or DMA/RTIO
quiescence/reuse. Full old-baseline restoration and physical debug/Ethernet PASS,
192.168.2.3. Lease135.965s released/reacquirechecked. Evidence:
`evidence/rpc-terminal-hardware-2026-10-22/`. No Kasli/Si/SD/flash/OTP writes.

## Three malformed RPC/EOF cases physically observed —2026-10-22

Zero descriptor, unknown return tag and partial-float EOF each caused connection
termination with management alive. Every case used a fresh candidate load and
independent full old-baseline restoration; restored physical debug/Ethernet PASS.
Final192.168.2.3, lease released/reacquirechecked. No faulted-worker reuse.
Summary: `evidence/rpc-fault-suite-2026-10-22/summary.json`.
CPU1 cancellation progress/clean unwind NOT_PROVEN; outer restoration remains
required. No Kasli/Si/SD/flash/OTP writes or latest SD cold-boot claim.

## Malformed RPC zero-descriptor observation —2026-10-22

One real zero-length RPC reply descriptor caused connection termination while
management remained alive. Expected NAC3 method/receiver/args verified first;
no faulted-worker reuse. Full old-baseline restoration and physical debug/
Ethernet PASS at192.168.2.3. Lease132.905s released/reacquirechecked.
Evidence: `evidence/rpc-zero-hardware-2026-10-22/`.
CPU1 cancellation progress NOT_PROVEN; unsupported-tag/partial-EOF cases pending.

## RPC-parser qualified-input SD package —2026-10-22

Separate BOOT.BIN packaged from the newly JTAG-qualified CPU0; combined source/
artifact/serialized-payload checks PASS. Only CPU0 partition payload differs
from the prior package; all other payloads and destination/entry addresses match.
Evidence: `evidence/rpc-parser-sd-package-2026-10-22/`.
Old package preserved; no card write or cold boot. Board remains restored baseline.

## RPC-parser CPU0 candidate hardware qualification —2026-10-22

New CPU0 with extracted scalar RPC parser and corrected startup diagnostics
passes extended JTAG qualification. Only CPU0 changed in the candidate manifest.
Lease176.266s covers load, physical TTL/CoreDMA/analyzer/MonInj, three cycles
full CoreDMA and native exceptions, post-error debug/Ethernet, and old-baseline
restoration with physical debug/Ethernet PASS. Restored192.168.2.3, lease released.
Evidence: `evidence/rpc-parser-hardware-2026-10-22/`. No Kasli/Si/SD/flash/OTP
writes. No promotion of normal image/package. Physical malformed-RPC cancellation
and latest cold SD boot remain untested.

## Combined source-input binding — 2026-10-21

The one-command release verifier now requires a hash-pinned source-input manifest
and rechecks retained PS export, both exact37-file SDT trees, generated HDL files
and raw/normalized XCI equivalence. Combined verification PASS. Two new tamper/
path/file-set controls and three release admission tests PASS. Evidence:
`evidence/source-release-chain-2026-10-21/combined-source-inputs.json`.
Offline only; no hardware changes or cold-boot claim.

## Source-reconstructed PS to firmware/PL inputs — 2026-10-21

Fresh SDT generation from the reconstructed XSA PASS: all37files byte-identical
to the qualified firmware input tree. The fresh relocated raw XCI is also
byte-identical to the input already normalized/synthesized and built on Dell.
This connects source-reconstructed PS to the existing firmware/PL evidence
without another identical build. Evidence: `evidence/ps-source-sdt-2026-10-21/`.
No hardware access. Empty-host bootstrap, firmware binary reproducibility and
latest-package cold boot remain open; package selections are unchanged.

## Piotr PS source reconstruction — 2026-10-21

Fresh Dell export from the three pinned Piotr Tcl files PASS;168files transferred
with hash checks. All PS parameter values and pin/interface/address/property
reports match the retained export. Fresh HDL/XDC/CSR/init generation is byte-exact.
XSA PS initialization bytes match; only three metadata timestamps differ.
Evidence: `evidence/ps-source-export-2026-10-21/`. Source reconstruction closes
this part of the external-export gap; source bootstrap, new-XSA SDT generation,
normalized-IP/full release rebuild and latest cold boot remain separate.
No hardware changes; existing qualified manifests still select prior artifacts.

## Serialized PMU/FSBL/PL verification — 2026-10-21

Boot-header checksum/layout and exact serialized PMU129,760B, FSBL155,864B,
PL3,202,404B payloads PASS. The combined offline verifier includes these checks.
Two new tests cover each component/header corruption, wrong PL bytes and
ELF gaps/overlaps; three existing release admission tests PASS. Reports:
`evidence/qualified-sd-package-2026-10-21/serialized-boot-components.json` and
`evidence/source-release-chain-2026-10-21/combined-all-payloads.json`.
No board access or image changes. BSS/execution/latest cold boot remain unproven.

## Combined offline release verification — 2026-10-21

`make verify-local-release` now rechecks candidate/proof binding, unchanged PL
build inputs/reports, exact qualified FPGA payload equivalence, package role
hashes, worker embedding and serialized CPU partitions in one command.
Retained release PASS; three negative admission controls and five existing
package/payload tests PASS. Evidence:
`evidence/source-release-chain-2026-10-21/combined-verification.json`.
No hardware access or baseline changes. Latest package cold boot remains NOT_RUN;
see `docs/BUILD_RECIPE.md` for the command and verification limits.

## Fresh-source PL release chain — 2026-10-21

Clean source HDL generation, explicit PS IP normalization and full Dell Vivado
2025.2 build PASS. All16 pinned inputs remain unchanged. Setup/hold/pulse slack:
1.900/0.016/2.500ns; complete routing, no unconstrained internal endpoints,
known RTSTAT-10 warning only. External I/O delay coverage remains incomplete
(one input/five outputs); this is not absolute pin-timing qualification.

The new bitstream contains exactly the same3,202,404 configuration bytes as the
candidate that passed extended physical TTL/CoreDMA/exception/debug/Ethernet
checks. Payload SHA-256:
`57ce1a7974b9ff1d8a6bd9e65bdc514e4ea61498b567211f11a8e8fc457194a2`.
Only the header generation time differs. This comparison is offline, not another
hardware run. Evidence: `evidence/source-release-chain-2026-10-21/`.
The board retains the restored older qualified runtime. The coherent candidate
SD package remains cold-boot NOT_RUN; no card/flash/OTP writes were performed.
PS export/bootstrap and complete firmware reproducibility remain separate gaps.

## Historical baseline — 2026-10-08

Stan: 2026-10-08. **Pełna Definition of Done nie została osiągnięta.**
Fizyczny Genesys wykonuje standardowe kernele ARTIQ przez Ethernet z RPC,
TTL loopback i local CoreDMA (216 impulsów/432 zbocza); szczegóły i granice
w docs/CORE_DMA.md. To runtime integracyjny, nie kompletny standardowy core.
Starszy obraz SD przeszedł cold boot; nowy obraz CoreDMA jeszcze NOT_RUN.
Aktualny priorytet: satelita DRTIO do istniejącego Kasli master dla przyszłego
DAC AD9172. PHY GTHE4 ma build i fizyczny internal-PMA PRBS7 PASS; symulacje protokołu PASS;
fizyczny link i recovered-clock/jitter-cleaner testy pozostają NOT_RUN.

Punktem bazowym jest praca Piotra: `main@e15b8a2` i `wip@b25e75b`.
Rozwój odbywa się na `bringup/genesys` wyprowadzonym z `wip`. Oryginalne
commity i pełne historie pozostają dostępne w mirrorach i bundle.

Klasyfikacja dotyczy integracji na Genesys, nie jakości bibliotek zewnętrznych:
DONE = wykonana i sprawdzona deklarowana część, PARTIAL = część implementacji,
STUB = imitacja interfejsu bez funkcji, BROKEN = wykazany błąd,
MISSING = brak integracji, OBSOLETE = rozwiązanie historyczne wymagające wymiany.
PASS w symulacji lub buildzie nigdy nie oznacza PASS hardware.

| Subsystem | Piotr | Duke | upstream / inne | Obecny status Genesys | Test / dowód |
|---|---|---|---|---|---|
| build | PARTIAL: Rust, Vivado, Vitis, Yocto | Nix/nightly 2023; własny target JSON | Cargo stable, Migen/Vivado, AMD CMake/SDT | PARTIAL: R5/A53, oba bitstreamy, PMU/FSBL i dwurdzeniowy runtime load/run/RPC PASS; pełny runtime PARTIAL | `make test hdl`; logi w evidence |
| PS | Własne TCL, eksport pinów/XCI | ZCU111 HAL i SLCR | AMD PS IP; LiteX ZynqMP | PARTIAL: zachowano TCL Piotra; wariant HPM0/125 MHz | Vivado 2025.2 blinker/local RTIO PASS; JTAG/PS/CSR hardware PASS |
| AArch64 | main: biblioteka C ABI; startup delegowany BSP | Własny startup, wyjątki, multicore | AdaCore 0.2.0, aarch64-cpu | PARTIAL: fizyczny A53/EL1 OCM PASS; DDR startup/MMU diagnostyki PASS | JTAG + UART evidence; autonomiczny boot NOT_RUN |
| R5/OpenAMP | wip: BSP C i przykład echo; Rust pusty loop | Brak równoważnej ścieżki | AMD/OpenAMP/libmetal | PARTIAL: oryginalna biblioteka kompiluje; brak wykonania kernelów | Cargo R5; OpenAMP hardware NOT_RUN |
| DDR | Dynamiczne SPD/FSBL, lokalne xfsbl_ddr_init.c | Własny SPD/PHY dla ZCU111 | AMD FSBL + Digilent BSP | PARTIAL: FSBL Piotra + AMD 2025.2 uruchomiony; DDR test 128 KiB PASS | evidence/a53-ddr-hardware-2026-10-07.json; pełny zakres/stress NOT_RUN |
| UART | MIO18–19 / 115200, BSP C | UART + generator baud | AdaCore UART/embedded-io | DONE UART diagnostic: TX i PING/PONG fizycznie PASS | `evidence/a53-ocm-hardware-2026-10-07.json` |
| GIC | R5 helper używa XScuGic/IPI | Własny GIC400 | arm-gic 0.6.1 | DONE diagnostic PPI30: fizycznie PASS, poprawiony widok EL1 NS | `evidence/a53-ocm-hardware-2026-10-07.json` |
| timer | PS TTC0 skonfigurowany; brak testu ARTIQ | Global timer/time/async delay | Generic A53 timer | PARTIAL: polling i PPI30 fizycznie PASS | Częstotliwość fizyczna niezmierzona; evidence OCM |
| clocks | TCL i FSBL PS PLL; LED counter | Własna inicjalizacja SLCR PLL | AMD; LiteX config/preset | PARTIAL: local-rtio żąda PL0 125 MHz | Estymacja counter/monotonic około 125 MHz PASS (5% tolerancji); nie precyzyjna kalibracja |
| Ethernet | ENET0 MIO26–37, MDIO76–77; Linux | GEM/PHY/smoltcp; uwagi o ograniczeniach TX | AMD GEM, Linux macb; Zynq7000 NAR3 | PARTIAL: GEM0 bare-metal DHCP/ping/TCP echo fizycznie PASS; Rust management i kernel load/run/scalar RPC fizycznie PASS | MDIO/link/DHCP/20 ping/1,129,210 B TCP PASS; rzeczywisty scalar RPC PASS |
| AXI | Historyczny read-only slave 0x80000000; usunięty z późniejszego kodu | AFI HP/HPC rejestry, bez ARTIQ | LiteX AXI2Wishbone; MiSoC CSR | PARTIAL: HPM0_FPD -> CSR 0xA0000000; naprawiony importer PS | Symulacja AXI/ID/backpressure/CSR PASS; fizyczny CSR readback przez PS DAP PASS; A53 MMIO counter via TCP PASS |
| RTIO | MISSING: tylko migacz LED | MISSING integracja ARTIQ | ARTIQ TSC/Core/SED/KernelInitiator | PARTIAL: prawdziwy upstream RTIO, 2 kanały, coarse 8 ns przy 125 MHz | Kernel→CSR i fizyczny JB1→JB2 TTL loopback 10/10 PASS; 100 us, stałe15mu |
| TTL output | MISSING | MISSING | ttl_simple.Output | PARTIAL: JB1/AE13, LVCMOS33 z XDC Piotra | Odstęp zboczy 50 taktów w symulacji; fizyczny determinism NOT_RUN |
| TTL input | MISSING | MISSING | ttl_simple.Input | PARTIAL: JB2/AG14, synchronizacja i timestamp FIFO | Symulowany loopback PASS; fizyczny loopback NOT_RUN |
| DMA | MISSING | PS/SD/GEM DMA ≠ RTIO DMA | ARTIQ RTIO DMA; zynq DMA adapter | PARTIAL: local scalar CoreDMA API + persistent DDR + FPGA playback PASS; wide/DDMA pending | core-dma-hardware-2026-10-08.json:216 pulses/432 edges; lifecycle/errors PASS |
| analyzer | STUB serwera TCP1382 | Brak integracji | ARTIQ analyzer + NAR3 protokół | MISSING sprzętowy recorder/DDR i obsługa sieci | NOT_RUN |
| moninj | STUB serwera TCP1383 | Brak integracji | ARTIQ MonInj | PARTIAL: CSR probes/injection; TCP nadal STUB | Fizyczny CSR output probe PASS; pełny protocol NOT_RUN |
| management | STUB: handler `pass`, TCP1380 | Nie zastępuje NAR3 mgmt | artiq-zynq management | PARTIAL: Rust A53 + AMD/lwIP TCP1380; GetLog/ClearLog/read-only metadata | Aktualny artiq_coremgmt log/config oraz 9 testów hardware PASS |
| RPC/kernel | STUB: LoadCompleted/KernelFinished bez wykonania ELF | Board runtime, nie runtime ARTIQ | NAR3 loader/ksupport/RPC/unwind | PARTIAL runtime: TCP1381 → rzeczywisty loader i wykonanie CPU1 → scalar RPC, physical TTL i native exception/unwind/recovery PASS; complex returns/cancellation pending | artiq_run/RPC 5/5; TTL10/10; exception suite30 experiments PASS; ABI QEMU/hardware PASS |
| DRTIO | MISSING | Brak ARTIQ GT layer | ARTIQ protokół + GT-specyficzne PHY | PARTIAL: board GTH diagnostic + internal PMA PRBS7 hardware PASS; satellite integration MISSING | 3 reset/negative-control/recovery cycles; 19 legacy/19 current RTL tests; remote link NOT_RUN |
| SD/QSPI | PS config, boot recipes | SDIO/ADMA/FAT, ograniczenia 1.8 V | AMD SD/QSPI, Linux | PARTIAL: physical SD BOOT.BIN PASS; QSPI NOT_RUN | sd-cold-boot-2026-10-08.json |

## Wyniki wykonane

- Pełne mirrory źródeł i pinowane submodules, w tym współczesne i historyczne
  wersje ARTIQ/Migen/MiSoC. Dokładne refs: `evidence/sources.json`.
- Historia Piotra: 58 osiągalnych commitów, dwie gałęzie, brak tagów.
  Zapisano cały log, statystyki, patch historyczny i wszystkie historyczne gitlinki.
- Naprawa wejść importera: cztery testy FAIL na `origin/wip`, pięć PASS po zmianie.
- Biblioteka main AArch64 oraz wip R5 kompilują na współczesnym stable.
  Odtworzenie przypiętych Rust 1.75/1.87 jest rejestrowane w logach buildu.
- `make test`: 12 testów host/symulacja, R5 staticlib, A53 ELF i walidator ELF.
  `make hdl`: rzeczywisty RTIO/AXI subsystem Verilog, CSR map oraz ROM init.
- Ten sam test RTIO działa z pinowanym ARTIQ Piotra oraz współczesnym ARTIQ
  `canonical/master`. To weryfikacja gateware, a nie zgodności firmware ABI.
- Nix metadata po rozwinięciu zagnieżdżonego `gen-machine-conf` przechodzi.
  Nie wykonano pełnego `nix develop` ani budowania całej closure.
- `make test-hw` bez wskazanego urządzenia zapisuje NOT_RUN i zwraca błąd.
  Nie używa symulacji jako zastępczego sukcesu hardware.

## Nowy wynik: kernel A53/AArch32 bez Vivado

`make test-kernel-abi` ma odtwarzalny runner i lokalny toolchain `.deb`
z przypiętymi wersjami/SHA-256. Wykonano test prawdziwego NAC3 kernela
na Cortex-A53 w QEMU: EL3/AArch64 → EL1/AArch32, loader M-Labs, i64,
hard-float, timeline i pusty automatyczny writeback. Przeszedł również
wariant aktualnego ARTIQ `EnvExperiment` + `TTLOut.pulse_mu()`. Celowo
błędny argument kończy test kodem 3; nie może zgłosić PASS.

Nie jest to fizyczny TTL: wywołania output są rejestrowane w modelu.
Brak obsługi aplikacyjnego RPC i unwind; cache/MMU w bare-metal probe
są wyłączone i test ten nie obejmuje ZynqMP peripherals. Przypięty
NAC3 pochodzi z 2026-05-12 i używa LLVM 19; HEAD z LLVM 23 nie był
budowany. Źródła obecnego ARTIQ pozostają bez zmian. Szczegóły:
[prototypes/kernel-abi/README.md](prototypes/kernel-abi/README.md).

## Co blokuje Definition of Done

Nie ustalono dostępnego Vivado ani dostępu do Genesys ZU-5EV. Nie użyto
niezidentyfikowanych lokalnych portów szeregowych ani urządzeń JTAG.
`make 0_platform` rzeczywiście dochodzi do uruchomienia Vivado i kończy się
`No such file or directory`. Bez niego nie uzyskano XSA/bitstreamu tego targetu.

Niezależnie od sprzętu pozostaje zasadnicza praca programowa: loader i wykonanie
kernelów, ABI kompilatora dla A53/R5, ksupport/unwind, networking i management.
Nie wolno opisywać tego jako wyłącznie problemu dostępności płytki.
Ani biblioteka Rust Piotra, ani port Duke nie są już gotowym ARTIQ core device.

## Kolejność dalszych etapów

1. Vivado: odtworzyć `blinker` PS/XSA/bitstream, sprawdzić eksport pinów i timing.
2. FSBL Piotra/AMD: UART, SPD/DDR, PMU/handoff, uruchomić diagnostykę tylko na A53#0.
3. Uruchomić i powtórzyć testy UART/DDR/timer/IRQ, zachowując raw logs.
4. Zsyntezować `local-rtio` w osobnym katalogu. Sprawdzić HPM0, zegar125 MHz,
   reset, CSR map i TTL loopback na JB1/JB2. Zmierzyć fizyczną latencję na oscyloskopie.
5. Wybrać i zamrozić kernel ISA/ABI; integrować właściwy runtime NAR3 wraz z
   management, ELF loading, ksupport i RPC. Patrz `docs/ARCHITECTURE.md`.
6. Test `artiq_coremgmt` i normalny eksperyment TTL. Dopiero potem DMA,
   analyzer i moninj TCP. DRTIO i AFCZ pozostają następne.

Każdy etap ma osobny commit i osobny rodzaj dowodu: build, symulacja albo hardware.

## Vivado i pierwsza próba JTAG — 2026-10-06

Wspólne Vivado 2025.2 zainstalowane offline; synteza kontrolna ZU-5EV PASS.
Pierwszy rzeczywisty build platformy ujawnił błąd zakresu zmiennej TCL
`artiq_variant` (plik properties jest source wewnątrz procedury); poprawiono
odwołanie na jawne globalne. Kontener wymaga `lsb-release`: bez niego
Vivado generuje wielowierszowy nagłówek hosta i niepoprawny Verilog.
Po obu poprawkach build blinker ponowiony w
`/srv/codex-hil-data/artiq-zynqmp/build-vivado/genesys-blinker`.

Połączenie hw_server/JTAG działa, lecz wykryta płytka ma `xc7a50t`,
nie Genesys ZU-5EV. Niczego nie zaprogramowano. Dowód:
`evidence/jtag-probe-2026-10-06.json`. Testy fizycznego Genesys pozostają
NOT_RUN; oczekiwanie na USB-JTAG właściwej płytki.

### Pierwszy odtworzony board bitstream — PASS

Migacz Piotra z prawdziwym PS IP/XSA zbudowano Vivado 2025.2.
Routing i bitgen PASS, WNS +2.426 ns, WHS +0.055 ns; zadane ograniczenia
czasowe spełnione. Dowody/hashe: `evidence/vivado-blinker-2026-10-06.json`.
Naprawa środowiska: `lsb-release` oraz wcześniejsze ładowanie Ubuntu
`libudev.so.1`, zgodnie z obejściem Dockera w vendorowym `bin/loader`
(który sprawdza tylko ścieżkę RHEL /lib64). Bez preloading routing kończył
się poprawnie, lecz WebTalk powodował crash realloc/libudev. Historyczne
`config_webtalk` nie istnieje w zainstalowanym 2025.2, więc nie zastosowano go.
To PASS buildu, nie hardware. Wariant local-rtio uruchomiony osobno.

### Local RTIO board bitstream — PASS

Wariant local-rtio (HPM0_FPD/CSR, dwa kanały TTL, PL0 125 MHz) przeszedł
pełny build Vivado 2025.2: XSA, synteza, routing, DRC, bitgen, csr-map.json.
WNS +2.893 ns, WHS +0.014 ns, zadane ograniczenia spełnione. DRC: zero
błędów, jedno ostrzeżenie RTSTAT-10 (net synchronizatora bez routable loads).
Zachowano raporty i ostrzeżenia vendor PS IP; PASS buildu nie zalicza
CDC/TTL/AXI hardware. Hashe: `evidence/vivado-local-rtio-2026-10-06.json`.
Fizyczne uruchomienie i runtime ARTIQ pozostają niewykonane.

## Pierwszy kontakt z fizycznym Genesys — 2026-10-07

Digilent 210383B7F02DA: JTAG wykrywa xczu5_0 i ARM DAP; debugger widzi
cztery A53. Migacz zaprogramowany do ulotnego PL przez JTAG, startup HIGH.
Odczyt PS przez XSDB PASS (PL0_REF_CTRL i UART0_REF_CTRL = 0x01010F00).
Dodatkowe raportowanie właściwości urządzenia przez Vivado zawiodło po
udanym programowaniu; zachowano surowy log i nie utożsamiamy końcowego
kodu tej sesji z sukcesem całego skryptu. Obserwacja LED oczekuje na użytkownika.
Pasywny UART 115200 na kanałach 2/3: zero danych w 5 s; funkcjonalny test
UART, boot firmware, DDR, AXI i local RTIO hardware nadal NOT_RUN.
Dowód: `evidence/genesys-hardware-2026-10-07.json`. Uprawnienia USB
nadane ręcznie przez użytkownika są tymczasowe (mogą zniknąć po reconnect).

## A53 / UART / timer / GIC — fizyczne PASS 2026-10-07

Użytkownik potwierdził miganie LED. Diagnostyka OCM na A53#0 uruchomiona
przez XSDB: UART TX PASS, PING/PONG/RX PASS, CNTPCT monotonic PASS,
przerwanie fizycznego timera PPI30 PASS (count=1 id=30 other=0). Powtórzono
po poprawkach przez zapisany runner i capture; wynik JSON i log UART:
`evidence/a53-ocm-hardware-2026-10-07.json`. Właściwy UART PS: FTDI kanał B
(by-id kończy się if01-port0), nie C/D. DDR = NOT_RUN.

Startup OCM adaptuje przypięte AdaCore start.S, pomijając DDR-zależne MMU;
oryginalny DDR build nadal się kompiluje. Naprawiono widok non-secure GICv2:
arm-gic 0.6.1 setup/ack korzystają z bitu/aliasów secure; EL1 NS potrzebuje
GICD_CTLR bit0 i zwykłych IAR/EOIR. Wyczyszczono pending SGI z boot/debug
i odróżniono je od PPI30. RX polling ma limit czasu, nie blokujące read(4).
CNTFRQ 99999000 jest stałą startupu AdaCore, nie pomiarem fizycznej
częstotliwości zegara — dokładność/częstotliwość pozostaje do walidacji.
Autonomiczny boot SD/QSPI i inicjalizacja DDR przez FSBL nadal NOT_RUN.

## PMU + FSBL + DDR + PS/PL + RTIO — 2026-10-07

Odtworzono FSBL i PMU firmware AMD 2025.2 przez SDT/empyro/CMake,
bez Vitis IDE i PetaLinux. Zachowano i skompilowano oryginalne
`xfsbl_ddr_init.c` Piotra (dynamiczne SPD), zamiast zastępować DDR
statycznymi parametrami. GNU Arm 13.2.Rel1 pobrany z oficjalnego repo Arm,
SHA archiwum zapisany w evidence; PMU używa dostarczonego GCC MicroBlaze.

Pierwsza próba FSBL bez PMU: DDR inicjalizował się, lecz handoff kończył
się ERROR_PM_INIT 0x6050. Naprawa: PMU przed FSBL, zgodnie z
[AMD UG1137](https://docs.amd.com/r/2021.2-English/ug1137-zynq-ultrascale-mpsoc-swdev/Loading-PMU-Firmware-in-JTAG-Boot-Mode).
Pełna ścieżka PASS (Exit from FSBL), DDRC STAT=1. Powtórzony A53 DDR
startup i test 128 KiB czterema wzorcami z cache maintenance PASS;
UART PING/PONG i PPI30 nadal PASS. Autonomiczny boot oraz długi stress
całej pamięci nadal NOT_RUN.

Local-rtio bitstream zaprogramowany do PL, PL0 divisor ustawiony z jego
TCL (125 MHz nominalnie), AFI i reset/isolation z wygenerowanego PS IP.
PS DAP zapis/odczyt CSR 0xA0000000 PASS, RTIO counter monotonic PASS,
zaplanowany impuls sprawdzony wewnętrzną sondą TTL PHY high/low PASS,
async errors=0. To nie potwierdza fizycznego TTL ani deterministycznej
latencji na pinie; użytkownik odłożył zworkę JB1→JB2.
GEM0 MDIO: PHY15 ID 2000A231, BMSR796D: link=1, autoneg_done=1.
Pakiety Ethernet i produkcyjny ARTIQ runtime nadal NOT_RUN/MISSING.
Dowód: `evidence/genesys-fsbl-rtio-hardware-2026-10-07.json`.

XSDB odrzucał PL CSR spoza swojej mapy: `force-mem-accesses 1`
użyte tylko w runnerze wyraźnie przeznaczonym dla local-rtio. Stary cache
`.Xil` powodował błąd XML open_hw_manager; izolowany katalog pracy pomógł.

`make test-hw-jtag` dodane: host uruchamia UART capture, diagnostykę A53
DDR/timer/IRQ, probe PS↔PL/RTIO oraz GEM0 MDIO. Seria powtórzona fizycznie:
10 diagnostyk PASS, Ethernet packets / physical TTL / DMA NOT_RUN.
Runner świadomie zwraca kod 2 (suite niekompletna), nigdy pełny PASS.
Dowód: `evidence/jtag-hardware-suite-2026-10-07.json`.

## Ethernet GEM0 — fizyczne pakiety PASS 2026-10-07

Odzyskany PS/FSBL Piotra wykorzystano do startu gotowego przykładu AMD
`lwip_echo_server` (2025.2, emacps 3.23, lwIP 2.2.0, xiltimer 2.3),
zbudowanego przez SDT/empyro/CMake i GNU Arm 13.2.Rel1. Nie przepisano
sterownika GEM ani obsługi jego DMA do Rusta. Vendor checkout/instalacja
pozostały bez zmian; patche dotyczą wygenerowanych kopii.

Poprawki: własny lokalnie administrowany MAC dla tej płyty, poprawna informacja
o porcie 7, jawne błędy DHCP bez niezweryfikowanego statycznego fallbacku,
20 s zamiast 5 s timeoutu TI RGMII autonegotiation. Adres PHY15 był
poprawnie wykrywany; timeout upływał przed odczytem kończącym piątą iterację.

Warm JTAG/processor-only reset zachowywał stan GIC z poprzedniego EL1 NS
programu. Zarejestrowano TTC0 pending/active, RPR=0xA0, brak tyknięć DHCP;
zakończenie znanego outstanding IRQ wznowiło licznik. Docelowy runner
wykonuje PS system reset, następnie PMU/FSBL i dopiero AMD EL3 aplikację.
Końcowy firmware nie zawiera ręcznej poprawki GIC. Przejście z diagnostyki
Rust EL1 do C EL3 wymaga tej ścieżki; reset procesora nie jest cold resetem PS.

Końcowy firmware odtworzony od zera, następnie pełny automatyczny runner
uruchomiony fizycznie: PHY15 1 Gb/s, DHCP 192.168.2.16, MAC
02:38:3b:7f:02:0d, 20/20 ICMP (0% loss), 1080 byte-exact TCP echo
przez 5 połączeń, 1,129,210 bajtów. GEM liczniki: TX1174, RX1238,
TX underrun/RX FCS/alignment/resource=0. Hashe ELF i użytych źródeł oraz
logi są w `evidence/ethernet-build-2026-10-07.json` i
`evidence/ethernet-hardware-2026-10-07.json`. DHCP adres może się zmienić.

Polecenia `make test-hw-ethernet` i `make test-hw-ethernet-bringup` dodane;
drugie obejmuje identyfikację JTAG, reset/start, UART/DHCP, MAC, ICMP, TCP
i MAC counters. Instrukcja: `diagnostics/ethernet/README.md`.
PASS dotyczy początkowego ruchu pakietowego, nie długiego stressu, link flap
lub prędkości 10/100 Mb/s. GEM DMA działa w tym teście; RTIO DMA to osobny
subsystem nadal MISSING. Networking/RPC/management produkcyjnego ARTIQ
nadal MISSING; ten ELF uruchamia diagnostykę echo, nie ARTIQ core device.

## Rust A53 + Ethernet + management — integracja fizyczna 2026-10-07

Zachowano architekturę Piotra C BSP → Rust staticlib. Nowy mały no_std
`boards/genesys_zu-5ev/2_firmware_a53` obsługuje aktualny protokół management
ARTIQ; AMD GEM/lwIP pozostaje sterownikiem i transportem. Nie przepisano
GEM do Rust ani nie przenoszono projektu do LiteX. Sześć testów protokołu
host PASS; świeży build host Rust + kontener AMD SDT/CMake PASS.
Reproducer: `scripts/build_a53_services.sh`; instrukcje i ograniczenia:
`diagnostics/services/README.md`.

Fizycznie PASS: aktualny CommMgmt, prawdziwy CLI artiq_coremgmt log i config,
ClearLog, fragmentacja/coalescing, równoległe sesje, odrzucenie zbyt długiego
klucza i nieobsługiwanego zapisu. Licznik local RTIO odczytany przez A53 MMIO
→ Rust → management TCP; zmierzona nominalna częstotliwość około 125 MHz
(tolerancja testu 5%, nie precyzyjna kalibracja). Ethernet po integracji nadal
20/20 ICMP, 1080 TCP echo / 1,129,210 bajtów, GEM błędy=0.
Dowody: `evidence/a53-services-hardware-2026-10-07.json`,
`evidence/a53-services-network-2026-10-07.json`,
`evidence/a53-services-build-2026-10-07.json`.

Naprawiona sekwencja startu debug: PS system reset → PMU/FSBL → programowanie
PL local-rtio → wygenerowany PS/PL setup i DAP CSR preflight → aplikacja A53.
Programowanie PL przed resetem PS nie zapewniało działającej konfiguracji:
A53 i DAP blokowały się na AXI. Zachowano nieudany test jako
`evidence/a53-services-missing-pl-2026-10-07.json`. Runner teraz sprawdza
rzeczywisty dostęp do CSR przed uruchomieniem CPU. To JTAG debug boot,
nie jeszcze samodzielny SD/QSPI BOOT.BIN.

Status runtime nadal **management-only**, nie pełny ARTIQ core device.
Port kernel1381 nie działa; loader/wykonanie kerneli, RPC, analyzer, moninj,
RTIO DMA i eksperyment fizyczny pozostają MISSING/NOT_RUN. Unsupported write,
flash, reboot i streaming PullLog zwracają błąd; brak fikcyjnego sukcesu.
Physical TTL input/output wymaga osobnego testu; zworka JB1-JB2 odłożona.

## Kernel ABI i loader na fizycznym A53 CPU1 — 2026-10-07

Nie zaczęto nowego loadera: wykorzystano zachowany upstream M-Labs ARM ELF
loader oraz działający NAC3/Cortex-A9 prototyp. CPU0 pozostaje AArch64
management/Ethernet, CPU1 wykonuje diagnostykę w EL1/AArch32 po stubie EL3.
Prawdziwy kernel aktualnego ARTIQ Core/EnvExperiment/TTLOut wykonany na
fizycznym CPU1: i64/hard-float/NEON/timeline/empty writeback PASS. Wywołania
RTIO output celowo trafiają do modelu; fizyczny eksperyment NOT_RUN.
Osobny realny odczyt PL RTIO counter z CPU1 AArch32 PASS. Umyślnie błędny
argument i64 został odrzucony, bez hardware exception; kontrola negatywna
PASS. CPU0 management przed i po obu wariantach PASS.

Rzeczywisty sprzęt ujawnił alignment fault: include_bytes! dawało ELF o
wyrównaniu 1, upstream loader wykonywał word load. Dodano aligned wrapper
własnego prototypu; nie modyfikowano formatu kernela ani kodu loadera.
Wysokie wektory resetowe SCTLR.V wyłączono w diagnostycznym stubie; fault
LR/SPSR zapisuje mailbox. XSDB cache-sync nie obsłużył przełączenia privilege
AArch32; dedykowany uncached mailbox odczytywany przez DAP AP0. To nie
polityka produkcyjnego cache/MMU. Pełna regresja QEMU pozytywna/negatywna/
aktualny ARTIQ również PASS po zmianie wyrównania.

Reproducer i mapa zarezerwowanej pamięci:
`diagnostics/kernel-a53/README.md`; `make test-hw-kernel-cpu1`.
Dowody: `evidence/kernel-cpu1-hardware-2026-10-07.json` oraz
`evidence/kernel-abi-regression-2026-10-07.json`.
Loader jako biblioteka i ABI mają fizyczny proof; sieciowe upload/load/run,
inter-core channel, allocator/cache produkcyjne, prawdziwe RTIO exports,
aplikacyjny RPC i exception/unwind nadal nie są zintegrowane. TCP1381 nadal
nie jest wystawiony jako działający runtime. Eksperymenty TTL odłożone
zgodnie z prośbą użytkownika do jutra.

## Host ARTIQ CLI — 2026-10-07

Osobny venv `venvs/artiq-host` na dysku danych, wspólne launchery
artiq_run/artiq_compile/artiq_coremgmt/artiq-host w ~/.local/bin.
Aktualny przypięty ARTIQ + kompatybilny sipyco + wcześniej przetestowany
NAC3/LLVM19, bez zmiany oryginalnych reference checkoutów. CLI help,
pip check, import NAC3, offline kompilacja GenesysTTL (ARM32 ELF 2620 B)
i rzeczywisty odczyt management log z płyty PASS. duration pulse_mu wymaga
jawnego numpy.int64, poprawiono przykład. Fizycznego eksperymentu nie
uruchamiano; firmware nadal management-only. Instrukcja: docs/ARTIQ_HOST.md;
dowód: evidence/artiq-host-install-2026-10-07.json.

## Sieciowy kernel runtime i rzeczywisty RPC — 2026-10-07

Połączono dotychczasowe etapy: C AMD/lwIP + Rust management na CPU0/AArch64
oraz Rust worker na CPU1/EL1 AArch32. Użyto zachowanego upstream ELF loadera;
serializer RPC i libio są niemodyfikowanymi kopiami M-Labs z przypiętego
commita. Nowa warstwa ZynqMP obejmuje startup, kanał shared DDR/cache,
transport TCP i wiązania API, nie nowy loader/protokół/driver GEM.
Alokacja przez istniejący linked_list_allocator 0.10.5: runtime i kernel
mają osobne sterty po 512 KiB. Pierwszy prawdziwy upload ujawnił brak eksportu
malloc; dodano malloc/free i realny alokator zamiast potwierdzać nieudany load.

Prawdziwy upstream artiq_run wykonał pięć świeżo kompilowanych kerneli
bez wyjść TTL. Token i64, rzeczywisty counter RTIO i float dotarły przez RPC
do hosta; float 3.75 wrócił na CPU1 i został potwierdzony drugim RPC.
Automatic empty asynchronous writeback obsługiwany upstream codecem.
LoadCompleted jest wysyłany po udanym dyld::load/relokacjach i sprawdzeniu
__modinit__; KernelFinished po rzeczywistym powrocie entry point.
Runtime mode: kernel-bringup. To nadal częściowy, nie produkcyjnie kompletny
ARTIQ core device.

Fizyczne PASS: błędny/out-of-bounds ELF, oversized upload (1 MiB limit),
nieobsługiwany TTL ELF (LoadFailed: unresolved rtio_output), fragmentowany
upload, jeden właściciel kernela, metadata management równolegle z RPC,
shared-counter-latch guard, repeated artiq_run oraz wszystkie dziewięć
management testów. GEM nadal 20/20 ICMP, 1080 TCP echo / 1,129,210 B,
liczniki błędów zero. Guard odrzuca CPU0 management odczyt counter podczas
pracy CPU1; hardware latch jest wspólny i nie powinien mieć dwóch czytelników.

Boot: reset PS → PMU/FSBL → PL/preflight → CPU1 worker → CPU0 networking.
Nowy runner CPU0 zachowuje pracę CPU1; stary halting-all-cores runner
pozostaje tylko diagnostyczny. Cache-maintenance CPU0 pochodzi z AMD;
CPU1 MMU/cache wyłączone zgodnie z wcześniej sprawdzonym proofem. Docelowa
polityka MMU/izolacji i cancellation/watchdog nadal PARTIAL. Initial timeout
postępu 30 s; RPC event max4096 B; scalar returns tylko n/b/i/I/u/U/f.
Wyjątki/unwind/host RPCException i complex returns wymagają dalszej integracji;
fail-stop wymaga restartu workera i nie raportuje fałszywego KernelFinished.

Instrukcja: boards/genesys_zu-5ev/3_kernel/README.md.
Test: make test-hw-network-kernel lub scripts/test_network_kernel_hw.py.
Dowody: evidence/network-kernel-{build,hardware,management,ethernet}-2026-10-07.json.
TTL exports jeszcze nie włączone; fizycznych impulsów/loopback nie uruchamiano.
RTIO DMA/analyzer/moninj/DRTIO nadal pending. Następny etap: rzeczywiste
rtio_output i TTL input, zgodnie z prośbą użytkownika eksperymenty jutro.

## Kernel → rzeczywisty local RTIO — 2026-10-07

Eksporty rtio_output, rtio_input_timestamp i rtio_input_data wiążą teraz kernel
CPU1 z istniejącym RTIO/CSR przez PS HPM0. now_mu/at_mu/delay_mu używają
64-bitowego rtio_now w PL, zamiast software NOW. Kolejność zapisów oparta na
M-Labs rtio_csr.rs: target, dane LSW (commit), status; 64-bit MSW→LSW.
Adresy oraz liczby słów generowane z mapy faktycznego bitstreamu. Własna
warstwa nie zastępuje RTIO/SED ani protokołu ARTIQ. Async errors przy Finished
pochodzą z rzeczywistego CSR i są write-one-to-clear, zamiast stałej zero.

Hardware PASS: wartość timeline 0x1234567887654321 i delay125, pusty input
FIFO zwraca -1, zaplanowany sample wejścia channel1/address3, timestamp
+10 taktów i odczyt danych 0/1, TTL ELF relocation bez uruchomienia. Zapis
sample jest rzeczywistym zdarzeniem RTIO, ale nie przełącza pinu wyjściowego
JB1. Pięć ponownych kerneli/RPC i management guard PASS. Kontrola negatywna
sample w przeszłości: PL o_status=2, mailbox RTIOUnderflow, startup-failed
bez fałszywego Finished; CPU0 management pozostaje dostępny. Worker wymaga
restartu po błędzie, nie obsługuje jeszcze catchable exceptions/unwind.

Build/simulation nie zastępują fizycznego pomiaru TTL. Physical JB1 output,
JB1→JB2 edge loopback, pulse-width/deterministic latency nadal NOT_RUN,
zgodnie z wcześniejszym odłożeniem eksperymentów. Wide output, tuple input,
DMA/analyzer/moninj/DRTIO nadal pending. Test bez zworki:
make test-hw-rtio-kernel; dokumentacja boards/genesys_zu-5ev/3_kernel/README.md.
Poprzednie wpisy „TTL exports pending” opisują historyczne obrazy.

Final physical runtime restored after the negative control:
CPU0 build-vivado/rtio-kernel-services, CPU1 build/kernel-worker-rtio-final.
Evidence: evidence/rtio-kernel-{build,hardware,negative,ethernet,management}-2026-10-07.json.
Prepared normal ARTIQ GenesysLoopback (100 us pulse): offline compilation and
on-board relocation PASS, execution NOT_RUN until physical jumper testing.

## Physical JB1→JB2 attempt — 2026-10-08

User fitted the jumper. First actual artiq_run loopback reached CPU1 RPC
but failed with connection reset; no valid edge result, hence NOT_VALIDATED.
Recovery/inspection blocked by USB write ACL lost after host restart:
Genesys serial210383B7F02D is USB001/006, codex-hil has read-only access.
Current restarted hw_server container is 172.17.0.2 (previous .3 stale).
CPU0 management remains responsive. Both-edge/100 us width fixture compiles;
hardware execution pending diagnosis/recovery, not declared PASS.
Evidence: evidence/ttl-loopback-2026-10-08.json.

USB access restored 2026-10-08. Mailbox showed unsupported host RPCException
from the first failed validation, not PL underflow (o_status=0). Full runtime
recovery passed Ethernet tests. Updated both-edge fixture reports FAIL
without throwing RPCException; runner rejects FAIL even when artiq_run exits0.
Physical attempt still FAIL: rising/falling timestamps -1. Independent
moninj override drives output probe 0→1, but input probe stays0. Pins AE13/
AG14 verified against Digilent master XDC. Jumper placement/contact needs
inspection; do not declare TTL/loopback PASS. Output override removed and
output returned low; worker and management remain running.
`make test-hw-ttl-loopback` repeats 10 genuine artiq_run kernels and validates
both edges, exact12500mu/100us width, no extra edge and fixed sampled latency.

## Physical TTL milestone — PASS, 2026-10-08

After user corrected the jumper from opposite rows to adjacent JB1/JB2,
10/10 standard artiq_run experiments passed on the physical board. Rising
and falling timestamps both present, width12500mu=100us in every run,
loopback latency15mu=120ns identical across10 runs, extra edge=-1. This
validates the actual kernel→local RTIO→JB1→wire→JB2→input FIFO→host RPC path.
Measured latency includes output pipeline, wire/input and synchronization;
it is not isolated pin propagation latency or external oscilloscope accuracy.
Management remains active after the series. Physical output/input and basic
experiment milestone now PASS, superseding earlier NOT_RUN/FAIL entries.
Production core completeness (exceptions, DDR qualification, standalone boot,
DMA/analyzer/moninj/DRTIO) is not claimed. Evidence ttl-loopback-2026-10-08.json;
initial failed attempt retained in ttl-loopback-initial-failure-2026-10-08.json.

## Native kernel exceptions and recovery — PASS, 2026-10-08

Integrated preserved M-Labs eh_artiq/libdwarf/libunwind and LLVM ARM EHABI
sources at the existing pinned artiq-zynq revision. No replacement unwinder,
DWARF parser or exception protocol. ZynqMP adapters provide exidx lookup,
explicit ARM invocation boundary, packet marshaling and recovery handshake.
Catchable exceptions: kernel ValueError, actual RTIOUnderflow/RTIOOverflow,
and host RPC ValueError. Reraise and finally PASS. Uncaught exceptions use
standard KernelException wire layout and reconstruct the actual Python type,
message and decoded device traceback. No false KernelFinished on error.

Final hardware suite: 3 cycles /30 artiq_run invocations, including reuse of
the identical TCP connection after a host-caught device error; each uncaught
kernel/RPC/RTIO error followed by fresh compile/load/execute/RPC without JTAG
or PS/PL reset. Counter continuous. Real input FIFO64 entries overflowed by80
scheduled samples, caught/reset successfully. Same-connection traceback check
also separately PASS with source filename/line/function from actual kernel.

On uncaught exception CPU0 copies the bounded packet before ACK. CPU1 resets
local RTIO, re-enters polling on a fresh stack and rebuilds private heaps;
old library invalidated, READY completes recovery. CPU0/network/GIC/PS/PL
keep running. Initial Vec packet used unaligned word stores and faulted under
MMU-off; bytewise volatile marshaling fixed it. Reused upstream abort handler
removed duplicate C abort; native LLVM objects replace bitcode LTO for GNU ld.
Rust/C unwind tables and linker exidx/extab bounds now explicit.

Regression: network/RPC5/5 plus native underflow/recovery PASS, physical TTL
10/10 (100us, latency15mu=120ns fixed), management9 tests PASS, GEM errors0.
Current runtime: build-vivado/eh-kernel-services + build/kernel-worker-eh-final.
Reproducer make test-hw-kernel-exceptions; evidence/kernel-exceptions-*-2026-10-08.json.
Historical pre-exception images/probes still describe fail-stop behavior.
Remaining: arbitrary hardware traps/Rust panic, cancellation/disconnect and
30s watchdog recovery, metadata>4096B, complex returns, MMU/cache/DDR production
qualification, autonomous SD/QSPI boot, DMA/analyzer/moninj/DRTIO.

## Standalone SD image — packaged, cold boot NOT_RUN (2026-10-08)

Built 3,413,000-byte BOOT.BIN with existing Piotr DDR/SPD FSBL, AMD PMU,
local-RTIO PL, current CPU0 runtime and embedded CPU1 worker. CPU1 bridge
clears cold mailbox and enters the verified EL1/AArch32 worker. CPU0 startup
waits at most five seconds for READY. Bootgen partition inspection confirms
CPU1 entry0x20000000, worker load0x20200000 and final CPU0 EL3 handoff.
Generated PS clock/AFI and AMD FSBL post-bitstream isolation/reset match
the tested JTAG sequence; actual SD boot remains NOT_RUN.

Embedded worker + updated CPU0 booted through JTAG: DHCP, ICMP20/20,
1080 TCP echo exchanges and zero GEM errors PASS. Genuine ARTIQ physical
TTL loopback10/10 PASS, 100us pulse and fixed120ns input latency.
This validates firmware changes, not BootROM/SD loading or FSBL PL loading.
Evidence: sd-boot-image-2026-10-08.json, sd-worker-jtag-2026-10-08.json,
sd-worker-ttl-2026-10-08.json. Reproducer/docs: docs/SD_BOOT.md.
No card/flash was written or formatted. Card availability/data preservation
awaits user information; no removable block device is visible on the host.

2026-10-08: user-provided32GB USB-reader card identified as /dev/sdc1
(28.8GiB FAT). Original System Volume Information/TLGLOG backed up on
large disk and preserved on card. BOOT.BIN3,413,000bytes copied, fsync/sync
and readback SHA-256 match PASS. Evidence sd-card-write-2026-10-08.json.
Cold board SD boot still NOT_RUN; card unmount requires greg sudo.

## Autonomous cold SD boot — physical PASS, 2026-10-08

User moved verified32GB card into J9, selected JP3 SD and switched board
on after UART capture armed. Log explicitly reports SD1 level-shifter boot,
BOOT.BIN, successful PL programming, all partitions loaded, CPU1 release
at0x20000000 and final CPU0 handoff. No JTAG download, register setup or
reset during this test. Both core services started, DHCP192.168.2.16.

Post-boot acceptance: management9 tests/actual artiq_coremgmt PASS; network
kernels5/5 plus native underflow/recovery PASS; physical TTL loopback10/10
(100us, fixed120ns input latency) PASS; Ethernet ICMP20/20 and1080 TCP echo
exchanges PASS; native exception suite3 cycles/30 invocations PASS, including
same-connection recovery and real device traceback. Evidence sd-cold-boot-*
including complete UART log and SHA-256 linked to written SD image.

One cold power cycle tested. Earlier SD NOT_RUN notes are historical.
DDR/cache/MMU production qualification, repeat cold boots, fatal-trap/timeout
recovery, DMA/analyzer/moninj/DRTIO and QSPI remain incomplete.

## Hardware RTIO DMA engine — PASS, 2026-10-08

Preserved M-Labs artiq-zynq AXI DMA reader connected to ZynqMP HP0(64-bit
data/49-bit address), upstream RecordSlicer/TimeOffset/CRIMaster and CRISwitch.
Existing CSR banks/addresses preserved; DMA bank3 and selector bank4 added.
DDR record buffer0x22000000 filled through DAP, autonomous PL playback.
Five hardware plays:20 pulses/40 physical JB1→JB2 edges match every expected
timestamp, width100us and fixed input latency120ns; AXI/RTIO errors zero.
Two deliberately late DMA plays correctly report native underflow with
channel1,timestamp0,address2; ACK clears error and next playback passes
without PS/PL reset. Test scripts/test_dma_jtag_hw.py / make test-hw-dma-engine.

Full bitstream timing PASS WNS+2.933ns,WHS+0.012ns at125MHz.15 RTL tests PASS.
Initial unrestricted synthesis terminated137 without RTL error; two-thread
retry completed. Reproducer scripts/build_rtio_dma.sh. Debug reset now selects
volatile alternate JTAG BEFORE system reset, preventing the inserted SD image
from racing FSBL download. New matching PS FSBL/PMU also built/booted.

Regression: DHCP/ICMP20/20/TCP echo1080/GEMerrors0 PASS, regular artiq_run
TTL10/10 PASS, native exception suite10 invocations PASS including recovery.
Evidence dma-build/engine-*/ethernet/ttl-regression/exceptions-regression.
Current board runs DMA gateware through JTAG with existing services/worker;
validated autonomous SD image remains unchanged and contains no DMA engine.

DMA overall PARTIAL: CoreDMA prepare_record/retrieve/playback_handle exports,
persistent named trace storage, lifecycle/limits and API hardware tests still
missing. No claim that ordinary ARTIQ CoreDMA experiments already work.
Next step reuse M-Labs recorder/runtime with ZynqMP storage/CSR adapters.

## Standard local CoreDMA API — physical PASS, 2026-10-08

Preserved M-Labs recorder/runtime originals and standard ABI/record format.
ZynqMP adapters redirect recording output, use32 fixed64KiB uncached DDR
slots at0x22000000–0x22200000 and drive already verified FPGA DMA CSRs.
Committed traces survive ELF replacement and uncaught exception recovery;
abandoned recorder cleared without touching other traces or resettable heaps.
NAC3 tuple ObjectHeader changed return ABI: plain older16-byte DmaTrace
initially decoded wrong pointer; pinned compiler needs24 bytes/header8.
Adapter/compile-time offsets fixed this; CoreDMA handle list also PASS.

Final suite3 cycles/21 artiq_run invocations,216 validated pulses/432 actual
JB1→JB2 edges. Named/handle playback,100us and64ns pulses with64ns gaps,
fixed120ns input latency PASS. Timeline restore/advance, overwrite, erase,
missing/stale handles, full32 slots, trace/name bounds, empty name/trace,
nested recording, DDMA rejection, invalid pointer, native DMA underflow/ACK
and next playback PASS. Uncaught host DMAError/device traceback then next
kernel PASS. Stored trace survives uncaught ValueError during another record
with same TCP connection. Regression TTL10/10, exception10, management9,
Ethernet DHCP/ICMP20/TCP1080/GEMerrors0 PASS. See evidence/core-dma-* and
docs/CORE_DMA.md; make test-hw-core-dma.

Final worker build/kernel-worker-dma-final. New BOOT.BIN prepared at
build/sd-core-dma-2026-10-08, packaging PASS; its cold SD boot NOT_RUN.
Current physical card still earlier validated non-DMA image. Current board
runs CoreDMA firmware through JTAG. Wide RTIO/DDMA, general hardware-stall
recovery and production DDR/MMU/cache qualification remain incomplete.


2026-10-08 DRTIO reprioritized for Kasli-master DAC satellite. Board clock
recovery resources confirmed in Digilent documentation: Si5342 IC46,
FPGA-driven SFP_REC_CLK input, cleaned GTH quad224 reference. Design and
validation sequence: docs/DRTIO_CLOCKING.md. No physical DRTIO/clock-lock
test has run; GTHE4 adapter/profile/reset FSM still missing. Existing
local RTIO firmware and bitstreams were not changed.


## 2026-10-08: DRTIO PHY preparation

Separate diagnostic GTHE4 X0Y7 raw20-bit PHY at2.5Gb/s synthesized with
Vivado2025.2 for both125MHz and factory156.25MHz reference profiles. Generated
RXOUTCLK and RX/TX user clocks are125MHz in both cases. PRBS/loopback/PLL
and reset status ports exposed. OOC synthesis is not board implementation
or hardware validation. Diagnostic elastic buffers remain enabled; final
deterministic adapter/satellite/reset and clock-forwarding top are missing.

Reproducer: make drtio-phy / make test-drtio-protocol; documentation in
diagnostics/drtio/README.md. Original Piotr ARTIQ1461cf9 and current
ARTIQ486e8f8 each passed19 DRTIO RTL simulations. Build verifier rejects
wrong line rate and incomplete synthesis. Evidence: drtio-phy-ref125,
drtio-phy-ref156, drtio-protocol-simulation and drtio-phy-validator-negative
2026-10-08 JSONs. Existing physical runtime was not reprogrammed.

Build compatibility: initial synth_ip in project mode produced Vivado
12-5447; replaced by create_ip_run/launch_runs/wait_on_run plus completion
check. An intermediate launch without create_ip_run failed12-821; corrected
and final two profiles synthesized successfully. Logs remain in
build/drtio-phy-2026-10-08. Vendor CPLL helper warnings are retained.

Existing Digilent HDMI Si5342 driver/profile and revC clock constraints
located in archived sources; exact origins/hashes in clock-source-origins.json.
HDMI profile is not suitable directly for125MHz SFP lock. Its I2C error
handling needs explicit propagation before reuse. Physical chip readback,
board-revision pin confirmation, profiles and lock tests still pending.


## 2026-10-08: physical GTH internal PMA loopback

Separate diagnostic board bitstream reuses Piotr PS/HPM0/Migen integration,
selects SFP (D10=1) and keeps module TX disabled (AB13=1). GTH X0Y7 uses
unchanged factory 156.25MHz reference, 2.5Gb/s raw20 PHY, RX/TX word clocks
125MHz. Three reset cycles passed CPLL/reset/clock status, clock ratios
within 1%, zero settled PRBS7 errors. TX PRBS15 / RX PRBS7 negative control
registered >12 million error cycles on each trial; after full GTH reset,
PRBS7 recovered with zero errors. Switching patterns alone did NOT recover
in the initial trial; the diagnostic does not expose RXPRBSCNTRESET, so
explicit reset is required. These are error-cycle counts, not BER estimates.

Full board build passed DRC and corrected timing: WNS +2.783ns, WHS +0.017ns,
all three Gray bus-skew checks passed (>6ns slack against 8ns requirement).
Build used resumed synthesis/routing after checked constraints corrections;
all initial and resumed logs are retained in build-vivado/
drtio-diagnostic-relocated-2026-10-08. This is not a clean-build claim.
Compatibility fixes are local to diagnostic platform/build scripts:
separate each IP's output directory, relocate only copied JSON XCI generation
paths, replace obsolete project-mode synth_ip with IP runs, select flip-flops
rather than similarly named logic when applying Gray constraints, and target
first-stage mr_ff register D pins (old Migen targets nets, ineffective here).
Original IP sources and archived Migen remain unchanged.

Evidence: evidence/drtio-top-build-2026-10-08.json and
evidence/drtio-phy-loopback-2026-10-08.{json,log}. Remote Kasli link, optical
path, RX symbol alignment, deterministic latency, Si5342 recovered-input
lock and ARTIQ satellite firmware remain NOT_RUN/MISSING. Internal PMA
loopback does not validate the external SFP/mux electrical path. No Si5342
configuration writes were performed.


After diagnostic testing, the prior CoreDMA PS/PL/firmware was restored.
DHCP, 20/20 ICMP, five connections/1080 byte-exact TCP echo exchanges and
zero GEM error counters passed. Standard artiq_run genesys_dma.py then
passed handle/name playback with 8 physical pulses/16 exact loopback edges.
Evidence: evidence/drtio-restored-core-2026-10-08.json. The board is left
running the integration runtime at192.168.2.16, not the GTH diagnostic.

## 2026-10-08: Kasli v2.1 master build in preparation

User requested standard Kasli at its latest hardware revision: v2.1,
Artix-7 XC7A100T, not Kasli-SoC. Separate upstream worktree builds a test
master at125MHz/2.5Gb/s, no EEMs and WRPLL disabled. Same ARTIQ486e8f8
snapshot as current Genesys host/protocol work; hardware revision selection
does not imply compatibility with a different existing system JSON.
Bootloader, ksupport and master runtime compile/link PASS with upstream
Rustnightly2021-09-01 and LLVM/Clang/LLD20.1.8. ELF32 RISC-V and runtime.fbi
length/CRC32 validation PASS. No successful Kasli bitstream or physical
Kasli test yet. Shared Vivado initially has only ZynqMP device support;
XC7A100T is missing. Installed-tree Add action requires renewed AMD token.
117 relevant offline packages (~2.47GB with installer files) fetched via
random access to SMB archive and cached for Add. Offline-image Add instead
attempts fresh installation and rejects available disk space, so it was
not allowed to replace the working shared installation. Firmware-only
build is PARTIAL, not deployable as a complete core-device package.

Configuration/reproducer: diagnostics/kasli-master/. Source revisions and
artifact hashes: evidence/kasli-v2.1-master-2026-10-08.json. Outputs in
build/kasli-v2.1-master-2026-10-08/generated/genesys_drtio_master.
Genesys remains running prior CoreDMA image; no hardware programming was
performed while preparing this Kasli build.

## 2026-10-09: shared Artix-7 support restored from SMB

Official installed-tree Vivado2025.2 `Add` completed offline with exit0,
without AMD authentication. Selected archives read from local cache; a
read-only FUSE view exposes the remaining real SMB tar entries for the
installer's all-Linux-archive presence check. No dummy archives or patched
installer. XC7A100T24 variants / XCZU5EV26 variants found; small synthesis
PASS for both Kasli v2.1 and Genesys ZU5EV. All threads retain the shared
Vivado launcher. Kintex-7 and other7-series families are not asserted.
Evidence: evidence/artix7-install-2026-10-09.json. Reproduction documented
in /home/codex-hil/docs/toolchains/vivado.md. Full Kasli master gateware
build resumed; timing closure/bitstream/hardware validation pending.

## 2026-10-09: Kasli v2.1 DRTIO master build PASS

Complete test-master package built from pinned upstream ARTIQ486e8f8:
bootloader, ksupport, runtime and gateware top.bit/top.bin. Vivado2025.2
synthesis/place/route/bitgen PASS; WNS0.141ns, WHS0.037ns, pulse width0.264ns,
zero violating endpoints and pre-bitgen DRC0 errors. Both .bit and .bin now
retained by the reproducible build script. Runtime FBI length/CRC32 and all
artifact hashes verified. Upstream OpenOCD+bscan-SPI built; artiq_flash
--dry-run PASS. No Kasli was programmed. Build-qualified test configuration
(no EEM,125MHz,WRPLL off), not a validated production/master-satellite link.
Inherited external I/O-delay / multiple-clock / unused SMA-clock warnings
are recorded in evidence/kasli-v2.1-master-2026-10-08.json for hardware and
constraint qualification. No unconstrained internal maximum-delay endpoint.
Package: build/kasli-v2.1-master-2026-10-08/kasli-v2.1-master-125mhz-artiq10-test.tar.gz.
Physical Kasli boot/Ethernet/DRTIO and Genesys satellite firmware remain pending.

## 2026-10-09: resumed DRTIO raw20 protocol integration

Genesys/Kasli USB connections are absent after host restart; no hardware
reset/programming was attempted. Existing completed Kasli v2.1 package and
physical GTH PRBS evidence are preserved. Raw20Codec reuses existing
MiSoC8b10b and ARTIQ ChannelInterface for future GTH integration. Three
wire-level simulations PASS against both Piotr's preserved ARTIQ and the
pinned current master snapshot: concurrent RT/AUX payloads with RX phase
offset, swapped-lane negative control and all16 ready/reset conditions.
Reproducer: make test-drtio-codec; evidence/drtio-raw20-codec-2026-10-09.json.
Codec is not yet connected to board diagnostic or satellite firmware.
GT alignment, Si5342 clock recovery, buffer bypass/deterministic latency,
remote link and auxiliary satellite firmware remain pending. Kasli1.1
board qualification was handed to a separate user-requested thread.

## 2026-10-09: Si5342 recovered RX clock — laboratory hardware milestone

| Subsystem | Piotr | Duke | Upstream reused | Current status | Test |
|---|---|---|---|---|---|
| PS I2C/Si5342 backup | Existing PS export reused; no board-clock driver reused | Not used | AMD XIicPs2025.2, Digilent mux protocol | DONE diagnostic | Two3072-register reads, identity/rev03 and12 page selectors verified |
| RX clock forwarding | Existing PS/Migen top extended locally | Not used | ODDRE1/OBUFDS/BUFGCTRL, Digilent clock pins | DONE diagnostic | Vivado timing/Gray CDC checks and physical IN0 LOS transition |
| Si5342 PLL lock | No clock profile reused from Piotr | Not used | Digilent generated DSPLL settings, Si5342 Rev-D register definitions | DONE laboratory; production integration PARTIAL | Independent PS125MHz lock, actual RXCLK lock, three loss/relock cycles |
| GTH under recovered-clock lock | Existing PHY diagnostic extended | Not used | AMD GTHE4 PRBS7 checker and user clocks | DONE internal loopback | Both TX/RX counters active, zero new settled PRBS errors after each reacquisition |
| Remote DRTIO clock/synchronization | Still pending | Not used | Existing ARTIQ protocol/PHY planned | MISSING hardware proof | Kasli/SFP link, deterministic latency, jitter and cross-board timing NOT_RUN |

The recovered user-clock target is nominal125MHz; the
GTH reference output remains156.25MHz. Profile P0=63/M=1386 gives a PFD
near1.984MHz and preserves the original13.75GHz VCO/N/R/output settings.
The profile is experimental, derived from the existing Digilent HDMI
configuration rather than certified by a new ClockBuilder Pro run. The
laboratory OOF window is widened; its absolute threshold and output jitter
are not independently measured. Self-loop lock does not establish an
accurate external time reference. Elastic buffers remain enabled.

`make test-hw-si5342` reproduces the clock test after the documented loader.
It saves/restores every touched volatile register and verifies real clock
activity/PRBS, not just ready flags. `make test-si5342` checks the frequency
plan and rejects the previously observed fractional-mode/clock-gate and
output-plan mistakes. No OTP/boot-flash writes or changes to original
source checkouts. See [Si5342 instructions](diagnostics/si5342/README.md).

Evidence: `evidence/si5342-readout-2026-10-09.json`,
`evidence/drtio-clock-forward-build-2026-10-09.json`, and final physical
clock/core-restore evidence recorded for this session.

Final restoration PASS: board DHCP address192.168.2.3, CPU1 ready,
ICMP3/3, normal `artiq_run examples/genesys_dma.py` produced eight physical
pulses/sixteen edges with the expected input timing. The previous local
ARTIQ integration runtime is running again; diagnostic PL is not left loaded.
Two complete clock-test sessions passed, six loss/relock cycles total.
Final evidence: `evidence/si5342-recovered-clock-2026-10-09.json` and
`evidence/si5342-restored-core-2026-10-09.json`.

## 2026-10-09 — upstream RT/AUX framing over physical GTH

The optional protocol diagnostic top integrates existing ARTIQ LinkLayerTX/RX
and MiSoC 8b/10b on actual GTH clocks. Three internal PMA loopback cycles
passed with zero new settled RT/AUX payload or frame-length errors. Each
cycle received more than 15,000 frames of each traffic type; deliberate raw
bit corruption produced over 60,000 receiver errors and clean recovery.
Alignment offsets varied after resets, demonstrating acquisition rather than
a fixed assumed word boundary. External SFP TX remains disabled.

Three simulations passed: all 20 aligner offsets, clean framed traffic and
encoded-bit corruption/recovery. Bitstream, timing, 318 first-stage CDC
register checks and nine Gray bus-skew checks PASS. Counter constraint
names were corrected after initial synthesis, then implementation resumed
from the preserved checkpoint. See diagnostics/drtio/README.md and
evidence/drtio-framing-hardware-2026-10-09.json.

This is link framing, not satellite packet execution, AUX firmware discovery
or deterministic latency. Elastic buffers and a fabric comma aligner remain
laboratory choices. Board temporarily runs diagnostic PL while the next
firmware clock-control stage is developed; normal runtime must be restored
after testing. No OTP/flash or other connected FPGA board was modified.

## 2026-10-09 — autonomous Si5342 diagnostic firmware

CPU0 firmware, using the maintained AMD XIicPs transport and validated
P0=63/M=1386 profile, independently bootstraps Si5342 from PS125MHz, resets
GTH, switches to RXCLK and monitors lock. Three physical one-second IN0
loss events each triggered PS fallback and RX reacquisition. All four
settled clock measurements passed with zero new PRBS7 errors. Saved volatile
registers were restored afterward; no OTP/flash. Evidence:
si5342-autoclock-hardware-2026-10-09.json. Firmware clock control PARTIAL:
autonomous diagnostic PASS; production satellite integration, time
synchronization, remote master and jitter remain NOT_RUN.

## 2026-10-09 — physical analyzer and MonInj PASS

| Subsystem | Existing work reused | Current status | Test |
|---|---|---|---|
| Analyzer | Upstream ARTIQ MessageEncoder, standard dump ABI/client | PARTIAL: local 256-record BRAM ring and network dump PASS; DDR-backed writer absent | Physical DMA dump37 records:16 output/16 input, stop; wrapped256-record TCP dump, reset/restart, native underflow record |
| MonInj | Existing ARTIQ gateware and CommMonInj client | DONE for the two local simple TTL channels; wider channel support and multiple clients pending | Probe subscriptions, injected high/low physically seen on JB1→JB2, readback, disconnect cleanup, invalid handshake rejection |

The normal runtime now uses `build-vivado/rtio-debug-fixed-2026-10-09/top.bit`,
CPU0 `build-vivado/debug-services-2026-10-09/amd/app/build/lwip_echo_server.elf`
and existing CPU1 `build/kernel-worker-dma-final`. DHCP192.168.2.3.
Standard analyzerTCP1382 and MonInjTCP1383 are active alongside management
1380 and kernels1381. Nine normal CoreDMA experiments validated72 pulses/
144 loopback edges. Native DMA errors mask255 and analyzer underflow record
passed additionally; management log retrieval still works.

FPGA timing WNS1.900ns/WHS0.016ns, checked42 first-stage CDC registers and
all existing CSR offsets/widths unchanged. BRAM wrap/stop/restart simulation
and AXI/local-RTIO regression PASS. Test runner fixes address the asynchronous
CommMonInj close/reconnect race and the actual `artiq_run --device-db` flag.
Initial build was superseded by the fixed output tree. A shell-script edit
during the fixed run interrupted only post-build verification; verification
was rerun explicitly against the completed bitstream and reports.

Evidence: rtio-debug-hardware-2026-10-09.json. Reproducer: docs/RTIO_DEBUG.md.
This finite BRAM prototype pauses capture briefly on retrieval, serves one
client per debug port and polls MonInj every500ms. It is not full upstream
analyzer DMA or production qualification. No other FPGA, OTP or flash write.

## 2026-10-09 — updated standalone SD image prepared

`build/sd-debug-2026-10-09/boot.bin` includes FSBL/PMU, the validated local
CoreDMA/analyzer/MonInj PL and CPU0 runtime, and the embedded CPU1 worker.
Packaging and partition-header checks PASS; source images physically
validated via JTAG. Card write and new-image cold boot NOT_RUN: the USB
reader/card is not present on the host and a physical power cycle requires
user assistance. Previous non-DMA SD image remains unchanged.
Evidence: sd-debug-package-2026-10-09.json. See docs/SD_BOOT.md.

## 2026-10-11 — encoded DRTIO packet and AUX simulation

Upstream master/satellite packet engines now have a port-local regression
through raw 20-bit 8b/10b codecs and comma alignment, rather than decoded
ideal wires. Echo response and scheduled TTL edge intervals PASS. AUX
Wishbone memory transfers, ring wrap, concurrent RT traffic, offset
acquisition, queue overflow and recovery PASS. Four new tests, all bounded.
Original upstream/submodule code remains unchanged.

Status: packet integration PARTIAL (simulation PASS); physical satellite
packet execution, AUX firmware discovery/routing and external master
synchronization NOT_RUN. This does not upgrade physical framing results
into packet-layer hardware results. Working normal core was not reset or
reprogrammed. Reproducer: `make test-drtio-raw-packets`; evidence:
`evidence/drtio-packets-simulation-2026-10-11.json`.

## 2026-10-11 — time-slotted physical packet diagnostic prepared

Six packet-probe/regression simulations PASS. Upstream master/satellite RT
packet engines are connected to one raw20 codec, with time slots and an
asynchronous reply FIFO so each request and reply can traverse the same
physical GTH loopback. The backend checks CRI fields and synthesizes replies;
it does not execute local RTIO/SED. Echo, set_time, extended writes,
buffer-space replies, read/event/timeout/overflow, dropped-reply timeout,
unknown-type and truncated-header errors plus clean recovery simulated.

The original satellite truncation guard is unreachable in both pinned and
archived modern ARTIQ; a guarded local subclass corrects its nesting without
editing original sources. Tiny negative-control tests PASS on both snapshots.
A test also caught diagnostic timeout loss when disabling the generator;
request-based arming fixes it. See docs/DRTIO_PACKET_TRUNCATION.md and
new simulation evidence. Current FPGA build/hardware validation in progress;
this section alone is not hardware evidence.

## 2026-10-11 — physical RT request/reply packets PASS

| Subsystem | Current status | Physical acceptance |
|---|---|---|
| RT packet serialization/parsing | PARTIAL: diagnostic physical request/reply path PASS; production satellite absent | 36 cases,36,239 requests across three GTH resets, exact drained-counter conservation |
| Satellite command backend | STUB for RTIO execution: deliberately checked diagnostic CRI responder | set_time; channel/address/timestamp and extended512-bit write payload; buffer space; read data/timestamp, timeout and overflow |
| Error handling | DONE for diagnostic cases | Exactly one error/result per deliberately suppressed reply, CRI buffer timeout, unknown type and truncated header; clean echo recovery |
| AUX | PARTIAL: prior framing hardware and controller simulation PASS | CPU AUX protocol/discovery/routing hardware still NOT_RUN |
| External master and deterministic PHY latency | MISSING integration/qualification | SFP/Kasli link, synchronized RTIO/SED and GT buffer bypass still NOT_RUN |

Both directions use the same actual GTHE4/PMA loopback, with a laboratory
half-duplex slot scheduler and asynchronous reply FIFO. It is not a normal
full-duplex DRTIO topology and not a working production satellite. The CRI
backend does not drive TTL/SED. Separate native unknown/truncation/buffer
error counters establish which path fired. Positive traffic has zero new
satellite/master/FIFO errors. Each required result count exactly matches
sent requests after generation stops and pending slots drain. Sequential
DAP reads while traffic runs were superseded by this coherent acceptance.

Build: build-vivado/drtio-packets-armed-2026-10-11, bit SHA-256
12ae72ea4c027a45b244919e92e81ce1f8e7f84c27324346a577263911a6683b.
WNS2.641ns/WHS0.012ns, exact604 first-stage CDC bits and19 Gray bus-skew
constraints PASS. Existing PRBS7/clock-activity/mismatch/recovery also PASS
on this bitstream. Earlier builds were stopped as simulation/review exposed
missing diagnostics and the timeout-arm bug; final top-level was rebuilt
using official unchanged PS/GTH IP cache. Original checkout code untouched.

Two complete volatile load/test/restore sessions PASS; the second is the
exact-counter acceptance run. Normal CoreDMA/analyzer/MonInj PL and both
CPU images restored, DHCP192.168.2.3. Both restoration suites passed nine
normal DMA experiments (72 pulses/144 loopback edges), analyzer256-record
wrap/restart and MonInj physical loopback/injection/cleanup. GEM tests passed
20/20 ICMP and five byte-exact TCP echo connections per session. External
SFP TX remained disabled; no Si5342, SD/flash/OTP or other FPGA writes.

Evidence: evidence/drtio-packets-hardware-2026-10-11.json. Reproducer:
diagnostics/drtio/README.md, scripts/test_drtio_packets_bringup.py. Shared
Genesys flock held through reset/programming/tests/restoration. Remaining
next work: AUX controller/firmware, production satellite RTIO/SED wiring,
clock-manager integration and external Kasli synchronization.

## 2026-10-11 — PS/GTH AUX clock crossing

The next AUX integration preserves the upstream SRAM controller and moves
only its TX stream across clocks using a whole-packet asynchronous FIFO.
The controller/Wishbone remain on the PS clock; TX link uses the GTH clock
and RX retains its upstream recovered-clock memory writer. No original
ARTIQ/Migen sources were changed. See diagnostics/drtio/AUX_CDC.md.

Unrelated-clock simulation exposed a false first RX packet before
scrambler convergence. A 127-cycle recovered-clock startup quarantine fixes
that issue. Ring wrap, overflow/recovery and RT arbitration use the actual
upstream AUX controller, link layer and raw20 codec in these tests.

Status remains PARTIAL: this endpoint is not yet in the physical diagnostic
top-level. AXI decode/CSR mapping, additional CDC constraints, coordinated
reset integration, Vivado build and physical AUX/firmware tests remain
NOT_RUN. This step does not reset/program the Genesys or modify its running
local CoreDMA/analyzer/MonInj image. Firmware must wait for bridge drain in
addition to the upstream TX enqueue-busy flag. Independent GT reset while
the PS bridge runs is not supported yet.

Acceptance: `make test-drtio-aux-cdc` — five tests PASS. This includes the
maximum 1024-byte packet through upstream TX/RX SRAM and raw20 framing,
not only FIFO token testing. Evidence:
evidence/aux-cdc-simulation-2026-10-11.json (source/log SHA-256 recorded).

## 2026-10-11 — AUX bus decode and AXI error propagation

Offline integration components now reserve relative CSR0x00000–0x03fff and
AUX SRAM0x10000–0x13fff without high-address truncation aliases. Two bus
simulation tests PASS, including actual upstream AUX SRAM TX word
readback and RX window selection. No physical transactions were issued.

Inspection found that installed LiteX AXILite2Wishbone ignores ERR and
always returns OKAY. A checked local overlay reuses its FSM, terminates on
ACK or ERR and latches SLVERR. Read/write negative controls, response
backpressure and error-to-success recovery PASS (one additional test).
Upstream LiteX remains unchanged. Full AXI conversion/PS validation and
physical diagnostic top-level/CSR/reset/CDC integration remain NOT_RUN.
Evidence: evidence/aux-bus-simulation-2026-10-11.json. No board access,
reset/programming, persistent writes or running-runtime changes this turn.

## 2026-10-11 — standalone full-AXI AUX integration

AuxPS now joins full AXI conversion, the error-aware LiteX bridge, CSR/SRAM
routing and retained upstream AUX endpoint. Bank3 exposes AUX control and
RX ring registers plus bridge_busy/rx_up/in_reset. Private PS/TX/RX endpoint
domains share a reset input with FPGA reset synchronizers; enclosing physical
top-level must drive PS reset OR GT reset/not-ready. Transport stays alive.

One full AXI simulation test PASS: IDs/last, SRAM first/last word, CSR
length, SLVERR/no high-address alias, recovery and functional reset. It
caught two issues: aligned MiSoC CSR readback write68/read512 and CSRBank
ownership keeping the length register outside endpoint reset. Both fixed
locally; preserved dependencies unchanged. Simulation reset override is
functional only; hardware reset timing/active-transfer recovery NOT_RUN.

Standalone HDL with complete AXI/raw20/clock ports and map generated PASS.
This is not synthesis or hardware acceptance. Physical top-level embedding,
CDC/timing constraints, Vivado build and firmware AUX still pending. No HW
access this turn. Evidence: evidence/aux-ps-integration-2026-10-11.json.

## 2026-10-11 — Genesys AUX top-level HDL generation

Diagnostic --aux now embeds the full-AXI AUX block in Piotr's existing
Genesys PS/GTH platform. Existing monitor bank0 remains accessible; bank3
and 16 KiB AUX SRAM map are exported. Reset includes PS/monitor reset and
GT TX/RX PMA/done/active loss. External SFP TX defaults disabled.

HDL/map generation PASS using the preserved PS export and existing156.25 MHz
GTH IP. Generated exact153 first-stage synchronizer bits and five Gray
bus-skew constraints (three counters plus two13-bit FIFO pointers). These
are pre-synthesis counts, not Vivado retained-cell or timing acceptance.
Full AXI extra-monitor-bank simulation PASS; shell/Python syntax checks PASS.
Build wrapper now supports DRTIO_AUX=1 and checker requires five skew results.
Vivado synthesis/route and physical AUX/active-transfer reset remain NOT_RUN.
No hardware access. Evidence: evidence/aux-top-generation-2026-10-11.json.

## 2026-10-11 — AUX diagnostic Vivado build PASS

Physical Genesys AUX top-level synthesized, placed, routed and generated a
bitstream successfully with shared Vivado2025.2. Existing PS/GTH IP cache
reused. Exact153 retained first-stage synchronizer bits and five Gray
bus-skew constraints PASS. Timing closed: WNS2.696ns, WHS0.011ns, no failing
setup/hold endpoints. Build checker and artifact hashes PASS.

Build: build-vivado/drtio-aux-route-2026-10-11. Bit SHA-256:
c54dcb6e82f9d45b658de4762926ef75f18831242b9b3ad0ad40391b8aabdfc9.
Evidence: evidence/aux-vivado-build-2026-10-11.json. Source/dependency
manifest and all reports/logs retained in the build directory.

Full AXI functional reset simulation now aborts a1024-byte packet during
CDC enqueue, verifies cleared TX/bridge/length state, and successfully
sends a fresh packet after reset. PASS; this does not qualify physical
reset timing, stopped-clock reset or exact RX payload recovery.

No hardware access/programming/restoration this turn. Physical AUX remains
NOT_RUN. Next bounded acceptance is documented in
 diagnostics/drtio/AUX_HARDWARE_ACCEPTANCE.md: locked load/test/restore,
patterned SRAM/packet/ring/error/reset checks and normal-core regression.
Firmware AUX protocol/discovery/routing and external Kasli remain pending.

## 2026-10-11 — physical AUX controller/memory PASS

The routed AUX image passed the bounded physical Genesys test under the
shared board lock. Upstream AUX controller SRAM, independent PS/TX/RX
clocks, raw20/8b10b framing and actual GTHE4 PMA loopback participated.
Three GT resets,30 positive packets of4/12/68/1024 bytes (six maximum-sized),
ring pointer wrap and exact payload comparison PASS. Three deliberate
ring-overflow controls preserve seven readable packets, clear the flag and
successfully receive fresh packets.57 total sends,54 receives checked;
three deliberate discards,1704 payload words checked exactly. Length CSR
readback, GT/PRBS clock/error baseline and recovery PASS.

No firmware AUX protocol/CRC/discovery/routing is claimed. Active-transfer
physical reset remains NOT_RUN: sequential JTAG accesses cannot prove the
reset landed during a microsecond transmission. Functional RTL enqueue-abort
coverage remains distinct. External SFP TX disabled; no Si/SD/flash/OTP or
other board writes. Evidence: evidence/aux-hardware-2026-10-11.json.

Wrapper scripts/test_drtio_aux_bringup.py held the shared Genesys lease over
load/PHY/AUX/restore and normal-core regressions; released after129.218s.
Normal rtio-debug-fixed PL, debug-services CPU0 and kernel-worker-dma-final
CPU1 restored, DHCP192.168.2.3. Standard physical TTL/CoreDMA/debug tests
PASS; analyzer ring wrap/restart and MonInj PASS; Ethernet20/20 ICMP and
five TCP connections/1080 exchanges/1129210 exact bytes PASS. AUX firmware
handling is the next independent stage; remote Kasli remains NOT_RUN.

## 2026-10-11 — upstream Rust AUX codec in physical A53 firmware PASS

Unchanged current ARTIQ drtioaux_proto/libio and CRC library are linked into
a no_std AArch64 static library, with a small C ABI/envelope wrapper. AMD BSP
C harness provides MMIO/UART and two laboratory AUX roles on CPU0. No
upstream source modification or rewritten packet enum/serializer. Locked
Rust dependencies retained; existing Rust1.87/GNUArm13.2/AMD BSP used.
libio never_type uses scoped RUSTC_BOOTSTRAP. Host compatibility required an
explicit extern crate core for the old derive; original sources untouched.

Actual Piotr and current upstream host codecs generate identical seven
basic wire vectors; roundtrip/CRC/truncation/unknown controls PASS. This
comparison is limited to those basic packets, not all modern AUX variants.

Physical firmware PASS:31 request/reply exchanges using the actual GTH PMA
loopback, corrupted CRC rejection, unknown type rejection and echo recovery.
Requests cover echo, laboratory reset acknowledgement and destination status.
Destination replies DOWN because satellite RTIO is absent; ResetAck does not
imply production RTIO reset. Firmware idles after its bounded self-test;
there is no persistent autonomous AUX service or remote discovery yet.

AUX SRAM/PHY tests also repeated PASS. Shared Genesys flock covered139.957s
load/test/restore. Normal local core restored192.168.2.3; physical TTL/CoreDMA,
standard analyzer/MonInj ring-wrap/restart and Ethernet20/20 ICMP/five TCP
connections PASS. No Si/SD/flash/OTP or other board writes. Firmware ELF
SHA e1414739dea3b4707597a0c919ce4d9fc0e50d17d0c77fcee605c0cf44d955b0.
Evidence: evidence/aux-codec-reference-2026-10-11.json and
 evidence/aux-firmware-hardware-2026-10-11.json. Reproducer:
diagnostics/drtio/aux_protocol/README.md. Next work is a persistent handler,
TSC/control integration and real satellite RTIO/SED; remote Kasli NOT_RUN.

## 2026-10-11 — persistent minimal AUX responder PASS

After its original31-pair self-test, firmware now stays in a receive/dispatch
loop. Echo receives EchoReply; destination queries receive DOWN. Replies are
consumed without another response, preventing PMA-loopback storms. Malformed
CRC and unknown packets are dropped. Persistent ResetRequest is explicitly
unsupported and dropped until a real RTIO backend exists; the prior bounded
self-test's laboratory ResetAck remains separate.

Physical persistent service PASS:18 UART-injected AUX requests across three
rounds, nine response packets and nine ignored loopback replies, three each
bad-CRC/unknown/unsupported-reset drops, echo recovery after every set. Exact
UART event counts and no RX/SEND errors. All traffic traverses physical GTH,
but injector and responder share one A53. No remote Kasli, production
satellite RTIO/SED/TSC/reset or routing claim. Unchanged upstream Rust
codec/CRC and the previously routed AUX PL retained.

AUX memory/PHY and original firmware self-test repeated PASS. Shared lock
covered168.681s load/test/restoration. Normal local core restored192.168.2.3;
physical TTL/CoreDMA, standard analyzer/MonInj and Ethernet PASS. No Si/SD/
flash/OTP or other board writes. Evidence:
evidence/aux-service-hardware-2026-10-11.json. Reproducer: bounded AUX wrapper
--firmware ELF --service-test. Next offline step: connect retained upstream
satellite packet/CRI path to real RTIO/SED, with simulation before hardware.

### 2026-10-11 — real satellite SED simulation

PASS: retained upstream master packet serialization → checked satellite parser
→ actual SyncRTIO/SED → TTL PHY; four scheduled writes, exact four output
strobes/edges, preserved 32-clock intervals and no asynchronous SED errors.
Disconnected-frame negative control PASS with no strobes/edges. Uncompensated
latency is nine clocks to PHY strobe plus two to TTL: timestamp compensation
is still pending. Two output channels/eight SED lanes used to avoid retained
Migen zero-width address/counter elaboration failures. No original source or
hardware modified. Ideal single-clock packet wiring only; no physical DRTIO
satellite or remote synchronization claim. Reproducer and scope:
diagnostics/drtio/SATELLITE_SED.md; make test-drtio-satellite-sed.
Next: validate timestamp compensation, TSC load and error recovery offline,
then integrate the real backend into the physical diagnostic.

### 2026-10-11 — satellite time-load and underflow recovery simulation

Five satellite SED tests PASS. Serialized set_time loads counter1000 exactly
once and subsequent timestamped TTL events execute. A stale timestamp10 write
raises native CRI underflow, produces no output, and four later valid writes
execute with no extra strobes/edges. Diagnostic sender advance11 yields edges
at requested counter values; production master/SED semantics remain unchanged.
No GTH/CDC/external-clock proof or hardware access in this stage. Reproducer:
make test-drtio-satellite-sed; scope in diagnostics/drtio/SATELLITE_SED.md.
Next safe offline step: read/input and real buffer-space replies, then refactor
the tested backend for physical GTH diagnostic integration.

### 2026-10-11 — real satellite buffer-space and input reads

Seven satellite SED simulation tests PASS. Serialized buffer-space replies from
actual SED FIFOs are128→124→128 around four queued/executed writes. Upstream TTL
input PHY and InputCollector capture one simulated loopback rising event at253;
serialized read returns exact data1/timestamp253. Subsequent empty read returns
native timeout without overflow. Event-response overflow field is unspecified
by upstream and intentionally ignored. No packet parsing/buffer timeout errors.
No hardware access or physical input/synchronization claim. Evidence:
evidence/satellite-sed-io-simulation-2026-10-11.json; same Make reproducer.
Next safe step: extract reusable real satellite backend and connect it to the
existing physical GTH diagnostic, retaining bounded reset/test/restoration.

### 2026-10-13 — reusable satellite backend

Extracted SatelliteBackend with retained upstream TSC/SyncRTIO/TTL and checked
packet parser. All seven packet/SED/input/capacity/time/error simulations PASS
using the extracted module. Standalone Verilog generation PASS, artifacts in
build/satellite-backend-2026-10-13 on the data volume. No FPGA synthesis/routing
or hardware access performed. All domains deliberately map to sys; caller must
provide synchronous words or verified crossing. Production satellite reset/AUX
ResetRequest remains unsupported. Next step is lab GTH transport/common-reset
integration and simulation before routing and bounded physical validation.

### 2026-10-13 — KASLI03 handoff accepted

User handed over KASLI03 for master/Genesys integration and reports Kasli
loopback removed. Read rng-rpi's board-specific handoff. Read-only JTAG identity
PASS under KASLI01/02/03 shared locks: DNA0048458a64b04854, USB001:077,
topology1-6.2; raw logs copied to evidence/kasli03-handoff-2026-10-13.
No programming/reset/UART/network/clock writes performed; locks released.
Separate v1.1 master125MHz configuration added; build started on pinned current
ARTIQ, completion pending. Earlier v2.1 artifacts are incompatible and excluded.
Exact Kasli SFP downstream port awaiting operator clarification. Before SRAM
deployment, prepare RAM-only firmware boot: upstream bootloader tries flash
first. No flash modification authorized or performed. See diagnostics/
kasli-master/KASLI03.md. Remote Genesys transport integration remains pending.

### 2026-10-13 — Kasli1.1 master build and RAM-only preparation

Original pinned master build PASS: bit/bootloader/runtime complete,
WNS0.001/WHS0.061/pulse0.264ns, no violating endpoints; hardware NOT_RUN.
Evidence kasli-v11-master-build-2026-10-13.json. Narrow setup margin and inherited
external constraint warnings retained as limits. This flash-first image not loaded.
Prepared checked separate netboot-only source worktree, preserving upstream:
flash boot disabled, unique KASLI03 lab MAC02:4b:03:48:48:54/DHCP, no static
address/routes from persistent configuration. Reviewable overlay committed.
Initial shadowed-None compile failure fixed; netboot build restarted and ongoing.
No hardware access or storage/clock changes. Next: qualify netboot artifacts,
then bounded identified SRAM boot/network test with clock restoration addressed.

### 2026-10-13 — durable netboot build and bounded boot acceptance prepared

Netboot firmware compilation PASS. Previous FPGA build stopped during synthesis
without completion evidence; do not treat it as routed. Restarted in user
systemd service artiq-kasli03-netboot-20261013 with frozen script snapshot and
persistent log; no device access or locks held. Prepared KASLI03 bootloader-only
wrapper requiring reviewed netboot qualification/hash, exact DNA, shared Kasli
locks, UART CRC/DDR/netboot evidence and finally guarded diagnostic restoration
with bounded CSR verification. Wrapper hardware NOT_RUN; image still pending
routing. Bootloader stage does not upload runtime or initialize Si5324 via
runtime. Next: finish/qualify image, preflight wrapper, bounded bootloader test.

### 2026-10-13 — netboot network policy corrected during route wait

Inspected actual upstream network_boot: no DHCP client. Its use_dhcp console
field is configuration, not an acquired IPv4 address. Netboot-only image has
IPv6 link-local fe80::4b:3ff:fe48:4854/TCP4269; host interface scope and network
acceptance pending. Startup wrapper additionally requires Waiting for connections
and records DHCP not implemented. Raw runtime.bin is the protocol payload,
not runtime.fbi. No hardware access. Netboot routing still running; next safe
step is build acceptance followed by bounded bootloader SRAM test.

Netboot build qualifier added: checked overlay/revision, source selection,
config/part, timing/DRC, completion and artifact hashes. Original flash-first
build negative control rejected as expected; no qualification JSON generated.
Positive netboot acceptance pending current routing. No hardware access.

### 2026-10-13 — failed KASLI03 netboot deployment, restored diagnostic

Original qualification WITHDRAWN: compiler/source checks missed absent embedded
ROM. Standard Kasli CPU reset0x400000 fetched old flash bootloader/ARTIQ8 instead
of newly compiled netboot firmware. UART shows original bootloader DDR PASS,
old runtime VOR2309003 and volatile Si5324 internal125MHz initialization/lock.
Netboot-only hardware test FAIL; full-checker restored and CSR identity/EEM0/
GTP0/SFPdisable7 PASS. Shared three Kasli locks held across test/restoration;
Genesys untouched. No flash programming commands; content recheck NOT_RUN.
Exact original Si5324 register restoration NOT_PROVEN. Raw evidence:
evidence/kasli03-netboot-hardware-2026-10-13. Earlier clock_written=false field
corrected from actual console evidence; do not claim unchanged clocks.

Corrected overlay removes flash boot code, uses integrated128KiB ROM/reset0
and initializes ROM from ARTIQ bootloader.bin rather than generic MiSoC BIOS.
Manifest records embedded hash/size/reset; qualifier/wrapper now require it.
Old image negative control rejected. Corrected isolated worktree and durable
build started; physical corrected image NOT_RUN. Next safe step: qualify actual
embedded ROM and timing, repeat bounded bootloader-only test.

Corrected integrated-ROM build initially failed because upstream runtime assumes
SPI flash imports/reload/address even with no flash core. For the next bounded
boot-only acceptance, build explicitly contains bootloader only; no runtime
artifact claim. Compiled bootloader and actual ROM initialization PASS/reset0;
evidence kasli03-bram-initialization-2026-10-13.json. Durable FPGA build restarted,
routing pending. Prior netboot build evidence marked WITHDRAWN. No further HW
access after diagnostic restoration; runtime flash-free support remains pending.

### 2026-10-13 — KASLI03 BRAM boot hardware PASS; flash-free runtime compile PASS

BRAM bit SHA4fb33ce8..., WNS0.092/WHS0.051/pulse0.264ns. Actual ROM words
match compiled bootloader; generated reset0/ROM wiring verified. Physical boot
CRC/DDR initialization/memory test, disabled flash boot, forced MAC and listener
startup PASS. First automated run false-negative on MAC separators; fixed and
full repeated test PASS. Both restores full-checker CSR identity/EEM0/GTP0/
SFPdisable7 PASS under all three Kasli shared locks. No runtime upload, old flash
runtime or observed Si5324 setup in these corrected runs; Genesys untouched.
Raw logs evidence/kasli03-bram-netboot-hardware-2026-10-13. Network connections
and remote DRTIO NOT_RUN; prior first-image clock caveat remains historical.

Separate checked flash-free runtime overlay compiles bootloader/ksupport/runtime
PASS. Guards SPI imports/functions; no-flash flash/reboot return Error, panic
halts, config uses upstream NoFlash. mem.rs/csr.rs/regions.ld byte-identical to
physical BRAM image. Runtime hardware NOT_RUN; build evidence committed. Next
safe work: scoped IPv6 netboot connection and bounded clock capture/restoration
before uploading runtime; external satellite integration still pending.

### 2026-10-13 — IPv6 netboot negative/recovery test prepared

Extended bounded Kasli boot wrapper with optional interface-scoped TCP4269:
unknown command and boot-without-firmware rejection checked against UART,
fresh listener connection recovery and exact IPv6 neighbor MAC. No payload
upload/runtime/clock writes in this scope. Host IPv6 preflight before any HW.
Physical network test NOT_RUN: enp1s0 currently has no IPv6 address, sudo requires
password; requested explicit temporary link-local address from operator.
No privilege bypass, network mutation or new hardware access performed.
Safe independent continuation: satellite GTH/CDC and runtime clock restoration
preparation while host address is unavailable.

### 2026-10-13 — KASLI03 IPv6 netboot network hardware PASS

Operator provided enp1s0 link-local address. Scoped TCP4269 three connections,
unknown-command and boot-without-firmware rejection with exact UART evidence,
listener recovery and neighbor MAC02:4b:03:48:48:54 PASS. Boot CRC/DDR repeated
PASS. No runtime upload/execute, flash command, Genesys access or observed Si5324
setup. Shared three-Kasli locks held through full-checker restore/CSR PASS.
Raw evidence/kasli03-netboot-network-2026-10-13. Host temporary link-local retained.
Next safe step: bounded RAM firmware download without execution. Later runtime
clock initialization/sys switch may reboot to BRAM loader and need re-upload;
clock snapshot/restoration must be addressed before that execution step.

### 2026-10-13 — KASLI03 RAM firmware download hardware PASS

Uploaded1752788 bytes reviewed flash-free runtime.bin through native IPv6
netboot F/length/payload/OK; upstream UART reports completed download. No B
command or runtime execution, flash command, observed Si5324 setup or Genesys
access. RAM readback/checksum NOT_RUN; no independent byte-exact memory claim.
Boot/DDR/network negative/recovery and guarded full-checker CSR restore PASS
under all three shared Kasli locks. Evidence kasli03-netboot-download-2026-10-13.
Connection closure resets upstream downloaded flag; future execution requires
same-connection re-download/B after clock capture/restoration preparation.

### 2026-10-13 — KASLI03 Si5324 snapshot acquired

27 registers, two identical reads each, ID0182/PLLlocked: acquisition PASS.
Seven transient NACKs retried; I2C reliability PARTIAL. Shared three-Kasli locks
41.551s; no clock configuration/FPGA/flash writes. Original mux/bus CSR restored.
Decoded dividers match actual current ARTIQ Int125 profile exactly (including
both output dividers, CKIN2/free-run/BWSEL). No independent frequency/jitter or
restoration-sequence claim; snapshot covers driver-touched registers only.
Evidence kasli03-clock-snapshot-2026-10-13. Runtime remains NOT_RUN; next safe
step is hard-reset/sys-clock-switch and bounded restoration preparation.

### 2026-10-14 — clock/reset plan validated offline

Generated cfg confirms Si5324 soft reset, not GPIO hard reset. Checked snapshot/
driver plan covers23 configuration registers; excludes status/ID/136 commands,
requires deliberate calibration/readback/PLL/frequency and bus restoration.
Unstable duplicate-read negative control rejected/no plan emitted. Physical
restoration sequence still NOT_RUN. Runtime sys-switch/reboot to BRAM and
second upload flow documented but NOT_RUN. Runtime enables downstream TX:
all future execute sessions must also lease Genesys because of user's cable.
No hardware access this stage; evidence kasli03-clock-restore-plan-2026-10-14.
Next safe step: implement/test bounded baseline-profile restoration, then
controlled runtime startup under both boards' shared locks.

### 2026-10-14 — historical I2C hardware/firmware findings

Found primary Kasli issue46 (2019) on pullup strength, repeaters and low-level
margins, with maintainer-reported changes implemented. Exact board revision and
onboard Si5324 applicability unresolved; no claim this explains KASLI03 NACKs.
Upstream2020 driver fixed open-drain/phase handling;2018/2025 Si5324 reset-value
NACK special case does not match our read address/offset failures. Diagnostic
uses its own UART-side Python bitbang, so firmware-vs-hardware remains open.
References and exact commits in diagnostics/kasli-master/I2C_HISTORY.md.
No HW access; next safe step compare ACK timing and trace relevant schematics.

### 2026-10-14 — settled diagnostic I2C first hardware run PASS

54 reads/27 register pairs, zero NACK/retry, exact prior snapshot match/PLLlocked.
Timing overlay separates SCL falling from SDA changes, holds100us and samples
late. Earlier original run had seven retried NACKs; causal attribution remains
NOT_PROVEN pending fresh interleaved controls. Two delayed-ACK/true-NACK offline
controls PASS. Shared three-Kasli lease79.554s; routing restored, no clock data/
FPGA/flash/Genesys changes. Evidence kasli03-clock-settled-2026-10-14.
Next safe step: fresh original-vs-settled repeat, then bounded profile restoration.

### Continuation — fresh I2C A/B blocked before device access

Expected KASLI03 USB1-6.2 and UART disappeared. Original-timing capture aborted
before JTAG/UART/I2C; shared locks released. Host metadata inventory shows
Genesys and another FT4232H on historical KASLI01 path; no substitute access.
No new I2C measurements/configuration changes. Capture distinguishes absent
hardware from I2C failure. User clarification/reconnection needed; last settled
54 reads/zero-NACK result remains a single run, not causal proof.

### 2026-10-15 — KASLI03 returned; fresh I2C comparison

DNA0048458a64b04854 confirmed on USB1-2.4.1/001:019, UART channelC new hub path.
Wrappers support explicit location and UART-to-USB identity check. Fresh54-read
original run13 retried NACKs; subsequent54-read settled run zero. All values
identical/PLLlocked, mux/bus restored; no clock/FPGA/flash/Genesys writes.
Three shared Kasli locks covered each bounded session44.26/79.557s. Supports
timing-sensitive diagnostic behavior, not proof excluding electrical margins.
Evidence kasli03-clock-ab-2026-10-15. Next safe step: bounded profile restoration
using settled diagnostic reads, followed by cross-board-locked runtime startup.

### 2026-10-15 — KASLI03 volatile clock reset/restore hardware PASS

Under three Kasli locks149.249s, fresh baseline/disabled EEM/GTP/SFP verified;
soft reset136/0x80 produced expected value NACK;23 config registers restored,
fresh ICAL136/0x40, settled command bits/PLLlock, exact config/ID readback PASS.
No ordinary read/write retries. Diagnostic counter/host-time125.51–125.54MHz
within coarse ±1% nominal125MHz criterion; no ppm/jitter/phase qualification.
Mux/bus restored; no FPGA/flash/OTP/runtime/Genesys action. Two offline controls
PASS including rejecting config NACK and bounded recovery without repeated reset.
Evidence kasli03-clock-restore-2026-10-15. Runtime execution remains next stage,
with all connected-device locks, profile restoration and reboot/re-download.

### 2026-10-15 — current KASLI03 ARTIQ10 runtime starts from RAM: hardware PASS

Native netboot upload/B twice: first runtime initializes Si5324 and switches
sys clock/reboots to BRAM; second skips setup and starts matching current
ARTIQ10. UART management-active/accepting-network-sessions observed. No flash
commands/original flash runtime. Standard management client/kernel/remote DRTIO
still NOT_RUN. Two offline startup/reboot/panic controls PASS.

Shared Genesys+three Kasli locks held through load/UART/network/downstream TX
and restoration. No Genesys programming/configuration writes. Full-checker
CSR/disabled EEM/GTP/SFP restored PASS, then23-register clock baseline restore,
calibration/PLL/readback/nominal125MHz ±1% PASS and mux/bus restore. Volatile
Si writes explicit; no flash/OTP. Evidence kasli03-runtime-startup-2026-10-15.
Next safe step: repeat controlled startup with standard management queries
and then a simple local ARTIQ experiment, retaining cross-board leases/restore.

### 2026-10-15 — standard KASLI03 management hardware PASS

Two unmodified artiq_coremgmt log IPv6 connections PASS1909/2000 characters,
matching runtime ID and management/session startup evidence. Repeated RAM
startup/reboot/re-upload PASS. Cross-board locks retained through standard
client subprocesses and diagnostic/23-register-clock restoration PASS.
No flash/OTP; raw evidence kasli03-management-2026-10-15.

Simple local counter/wait/scalar-RPC example compiled rv32ima ELF32/RISC-V,
hardware NOT_RUN. NAC3 global delay name resolution fixed using core.delay.
Next safe step run experiment with actual scoped core address, retaining all
connected-board locks and restoration. Remote DRTIO remains NOT_RUN.

### 2026-10-15 — KASLI03 standard local kernel and RPC hardware PASS

Two standard artiq_run invocations compiled/uploaded/executed the rv32ima
counter probe over scoped IPv6. RTIO counter intervals1124392/1124776mu
exceeded the requested1000000mu wait; synchronous host RPC returned the
asserted0x12345678 value. No TTL writes. Standard coremgmt log also PASS twice.
This validates local kernel loading/execution, timeline wait and scalar RPC;
external DRTIO/AUX/discovery/TSC/remote TTL remain NOT_RUN.

Shared Genesys+three Kasli locks covered BRAM load, two-stage RAM startup,
clients and full-checker/23-register-clock restoration PASS. No Genesys
configuration, flash or OTP writes. Evidence kasli03-counter-2026-10-15.
Next safe step: prepare bounded external-link observation using both board
leases and reviewed Genesys diagnostic restoration before remote protocol tests.

### 2026-10-15 — external-link receive observer RTL simulation PASS

Existing ProtocolProbe checks a synthetic payload and cannot judge arbitrary
Kasli payload correctness. Separate LinkObserver uses unchanged raw20 codec,
comma aligner/upstream RX and four Gray counters, without a connected TX.
Twenty serial offsets PASS: exact arbitrary RT5/AUX4 words, one frame each,
disabled acquisition/counting and asynchronous management-clock visibility.
One test method/20 subcases,168.729s. Evidence link-observer-simulation-2026-10-15.
No hardware access. Not CRC/symbol-validity/link-up/synchronization proof.

External-link procedure diagnostics/drtio/EXTERNAL_LINK.md records required
both-board leases, RX-only first stage and full restoration. Integration into
diagnostic top, exact CDC/Gray constraints, timing-qualified bitstream and
bounded hardware wrapper remain next steps. The aligner must reset on lost
readiness before external use. External Kasli DRTIO remains NOT_RUN.

### 2026-10-15 — external observer top HDL/preflight PASS; route pending

Independent --observer/DRTIO_OBSERVER mode integrated in diagnostic top:
CSR bank3, external RX/PRBS-off defaults, hardwired optical TX disable and
zero TX data. Dedicated observer_rx domain resets alignment/counts on PS/
monitor reset or lost RX PMA/resetdone/active. LOS-only recovery requires
host monitor reset and discarded acquisition counts. RX reset/reacquisition
simulation PASS8.461s. Generated HDL structural checks PASS252 CDC bits/
seven Gray buses with exact synthesis guards. Not hardware evidence.

Initial route attempt withdrawn/stopped: CSRStorage.storage.reset did not
change actual storage_full reset values. Fixed, regenerated and verified
actual HDL defaults. Corrected build running in
build-vivado/drtio-observer-route-fixed-2026-10-15; route/timing/bitstream
acceptance remains PENDING. Evidence link-observer-top-preflight-2026-10-15.
No board/UART/network/reset/Si/flash/SD/OTP actions. Next: inspect corrected
Vivado result, address any timing/CDC issues, then bounded external RX wrapper.

### 2026-10-15 — observer bitstream BUILD_PASS

Corrected observer Vivado implementation/bitstream PASS; WNS2.770ns,
WHS0.002ns,252 retained first-stage synchronizer bits and seven passing
Gray-bus skew constraints. Optical TX hard-disabled in HDL; external RX/
PRBS-off reset defaults checked. Artifact SHA25663cc40e7e3ee1cba153aef8a96d0c61be9af1355b63099c58cb3f3eaf5f1a59a.
Evidence link-observer-top-build-2026-10-15.json. Build alone is not remote
link or deterministic-latency acceptance; hold slack is positive but small.

### 2026-10-15 — physical external KASLI03→Genesys RX clock/comma observed

Reviewed observer bitstream loaded under shared Genesys+three Kasli leases;
KASLI03 DNA0048458a64b04854 verified, current ARTIQ10 RAM startup, management
and two local counter/RPC experiments PASS. Four external snapshots show
status255 (PHY ready/module present/no LOS), alignment31 (aligned, offset15),
and RX/PS clock ratios near1.00002. RT/AUX word/frame counts all zero.
Optical Genesys TX hard-disabled. One receive epoch only: not a packet/CRC,
remote link-up/discovery, TSC/synchronization or deterministic-latency proof.

Restored Kasli full-checker/23-register Si5324 profile/calibration PASS; Genesys
normal PL/CPU1/CPU0 DHCP192.168.2.3 and TTL/DMA/analyzer/MonInj suite PASS.
Original session statusFAIL preserved: final Ethernet test used obsolete host
NIC default enp1s0. Separate four-board-locked explicit enp2s0 recheck PASS:
20/20 ICMP, exact neighbor MAC,5 TCP connections/1080 exchanges/1129210 bytes.
Wrapper now requires explicit restore network_interface. No extra FPGA reset
or programming needed for recheck. Final baseline restored/validated; locks
released. No flash/SD/OTP or Genesys Si writes; Kasli volatile Si setup/restore
explicit. Four offline acceptance/failure controls PASS.
Evidence evidence/kasli03-external-rx-2026-10-15/acceptance.json plus raw original
FAIL and recheck records. Next safe step: upstream ARTIQ idle return TX and
external AUX echo/status-DOWN service, retaining both-board leases/restoration;
never acknowledge production reset or destination-UP before real RTIO backend.

### 2026-10-15 — physical external Kasli↔Genesys AUX echo hardware PASS

External-only firmware uses unchanged current upstream Rust codec/CRC and
existing qualified AUX PL. It bypasses lab loopback self-test, selects external
RX/PRBS off, enables real ARTIQ idle/AUX TX after readiness and disables UART
request injection. Production ResetRequest remains unsupported; destination
status is DOWN. No simulated ResetAck or destination-UP behavior.

Real KASLI03 master LINK#0 RX became up; master log confirms remote replied
after1 packet. Genesys UART records1 EchoReply and71 DestinationDownReply,
zero SEND_FAIL/RX_ERROR/bad-CRC drops,2 unsupported request drops. The71 DOWN
replies are Genesys-side counts, not independently paired master receipts.
TSC/routing/rank/remote RTIO not implemented by this lab responder; master
initialization text must not be confused with synchronized-satellite success.

Full session PASS under Genesys+three Kasli leases: master RAM startup,
management/local counter-RPC tests, external AUX and restoration. Kasli
full-checker/23-register clock baseline restored PASS. Normal Genesys192.168.2.3
PL/CPU1/CPU0 and physical TTL/DMA/analyzer/MonInj/Ethernet checks PASS. Explicit
enp2s0 avoids previous obsolete-NIC check failure. No flash/SD/OTP or Genesys
Si writes; Kasli volatile Si setup/restore explicit. Leases released.
Six offline acceptance/failure tests PASS; external firmware compile PASS.
Evidence kasli03-external-aux-2026-10-15 and aux-external-firmware-build-2026-10-15.
Next safe stage: real satellite RT packet/SED backend clock/reset/CDC wiring,
then genuine TSC load acknowledgement, routing and remote TTL tests.

### 2026-10-15 — receive-clock real satellite transport RTL PASS

New SatelliteTransport connects existing real RT packet/SED/TTL backend to
AuxEndpoint decoded RT wires on RX clock. Existing whole-packet AuxTxCDC is
reused for16-bit replies crossing to TX, with whole-packet busy rejection and
sticky fatal fault. Actual TSC-load Gray counter crosses to PS; no TSCAck is
emitted by this module. AuxEndpoint exposes existing settled-ready qualifier.
Three simulations PASS11.173s: time load count1, real buffer128→127 replies,
TTL timestamp1450→edge1461, unequal RX8ns/TX11ns/PS13ns, plus unready-RX and
busy/drop negative controls. Testbench overlapping clock rename and held
notification sampling corrected; no passing hardware claim from those failures.
Standalone HDL generation PASS, top/CDC constraints/route/hardware PENDING.
Evidence satellite-transport-simulation-2026-10-15.json. No HW access this stage;
last physical baseline remains restored normal Genesys and Kasli diagnostic.
Next: AuxPS/top integration and actual-load CSR gating of TSC acknowledgement,
then genuine reset/routing and remote TTL; no fake production ResetAck/UP.

### 2026-10-15 — AuxPS/raw20/AXI real satellite integration RTL PASS

Optional AuxPS satellite mode now owns real RTIO/SED transport inside the same
three-domain common-reset group. Appended CSRs expose actual TSC-load count,
RT reply fatal fault, sticky SED flags and spread enable; AUX-only layout stays
unchanged. Six tests PASS: raw20/AXI two-reset-epoch TSC load count, four transport
controls including Kasli fine-width3, and legacy AUX PS regression. Raw20 test
40.125s, transport17.809s, legacy2.297s. Functional reset simulation does not
qualify asynchronous assertion/release timing in silicon. HDL generation PASS.

Kasli uses glbl_fine_ts_width3 (1ns wire machine unit/125MHz coarse clock).
Board integration now matches it; simple TTL remains8ns resolution. Initial
fine0 board build stopped/withdrawn before loading. Corrected top generation
verifies61-bit coarse counter/full_ts<<3,209 generated first-stage CDC bits,
eight Gray constraints and real load/error CSRs. New diagnostic mode
DRTIO_SATELLITE uses JB1/AE13 and JB2/AG14, no extra/unverified pins.

Corrected Vivado build running build-vivado/satellite-fine3-route-2026-10-15;
route/timing/bitstream qualification PENDING. No HW access this stage. TSCAck,
production backend reset/routing/destination-UP are NOT_IMPLEMENTED. Evidence
aux-satellite-integration-2026-10-15.json. Next inspect build constraints/timing,
then gate TSCAck on an actual new TSC-load epoch and validate under both-board
leases/restoration. Do not claim deterministic latency from this laboratory PHY.

### 2026-10-15 — fine3 satellite build and actual-load TSCAck physical PASS

Vivado fine3 satellite implementation PASS: WNS2.560ns/WHS0.007ns,209 retained
first-stage bits/eight passing Gray buses. Bit SHA9bacda697117c222dcc7c74cab0ed0c1447218614fb1e1ce631eb5afc79e3c41.
Build evidence satellite-fine3-top-build-2026-10-15.json supersedes pending route.

External firmware --external --tsc uses unchanged upstream Packet::TSCAck/CRC.
The shared C policy observes actual hardware count0 then increment1, rejects
stale/gapped/faulted observations, preserves consumed count across readiness
loss, and sends no synthetic acknowledgement. Native host compilation executes
the same header's controls; seven host acceptance controls also PASS. Qualified
ELFba905d3ff55ba863b00bc81d4ea071a48e0825b2b1cf110048a81042e6a69ff0.
Older non-final policy build never loaded and marked superseded; wrapper binds
TSC policy hash to current reviewed header before hardware access.

Physical session PASS under Genesys+three Kasli leases: Genesys BASELINE count0,
AUX_TSC ACK count1; native Kasli LINK#0 echo after1 packet and later log proceeds
past TSC without failed-to-sync timeout. Genesys119 DOWN replies,2 unsupported
routing/rank drops, no send/RX errors or TSC REJECT. Real RX-clock TSC loaded
from master RT packet and genuine AUX ACK received. This is only load/ACK
handshake acceptance: physical offset/jitter/repeated-reset deterministic
latency NOT_MEASURED. Routing/rank still timeout; production reset/remote TTL
NOT_VALIDATED. Do not infer destination-UP or full synchronization.

Raw START banner/optical_tx descriptor retain inherited no-RTIO-backend wording;
qualified loaded bitstream actually contains real RTIO/SED, with production
reset/routing/UP absent. Raw evidence remains intact and acceptance.json clarifies.
Normal Kasli diagnostic+23-register clock and Genesys192.168.2.3 dual-CPU local
TTL/DMA/analyzer/MonInj/Ethernet restoration PASS. No flash/SD/OTP/Genesys Si
writes; Kasli volatile clock restore explicit. All leases released.
Evidence kasli03-external-tsc-2026-10-15 and aux-tsc-firmware-build-2026-10-15.
Next safe work: actual SED/PHY reset while preserving TSC, with empty-buffer/
output-state proof, then routing/rank state and remote TTL experiments.

### 2026-10-15 — native-style separate RTIO/PHY reset RTL PASS

SatelliteBackend now inserts reset before domain merging: RTIO queue/input
control reset preserves output PHY state and running TSC; PHY reset is separate,
matching current upstream satman ResetRequest/reset_phy behavior. Registered
applied flags require four backend edges; AuxPS requests/statuses cross clock
domains, default cold holds asserted. SED sticky errors clear on RTIO reset;
RT reply transport faults remain fatal. No firmware ResetAck enabled yet.

11 tests PASS:3 new reset cases (queued outputs cancelled, combined output-zero/
reuse, pending input discarded without phantom capture, queue-only high-output
preservation, continuous TSC),1 raw20/AXI reset-control/two-epoch test,7 existing
SED/input regressions. Buffer124→128 from actual SED. Logs9.179/60.703/14.951s.
Common-reset simulation uses functional model, not silicon reset timing proof.
Initial combined-reset lab build stopped/never loaded after upstream comparison.
Corrected satellite-split-reset-route-2026-10-15 running:213 generated CDC bits/
eight Gray buses; route/timing/bitstream PENDING. No hardware access; prior
normal restored Genesys/Kasli state unchanged. Evidence
satellite-split-reset-simulation-2026-10-15.json. Next qualify build and implement
hardware-confirmed CSR hold/release in real AUX ResetRequest, preserving TSC;
then routing/rank and remote TTL. No production ResetAck/UP claim yet.

### 2026-10-15 — split-reset build qualified; reset firmware host controls PASS

Split-reset Vivado build PASS: WNS2.397ns/WHS0.010ns,213 retained CDC bits,
eight Gray buses; bit500206ab7b931263bc678a32ec74d204c0fb1cb9eca3bdaa8cb5a67f731ff244.
This supersedes previous pending build status. Not loaded on hardware yet.

Optional AUX firmware --external --tsc --reset explicitly confirms/releases both
cold holds before TX enable. ResetRequest then asserts only queue reset, waits
for hardware applied, holds100us, releases and confirms completion, PHY released,
unchanged TSC-load count and no transport/SED fault before encoding ResetAck.
Failure disables TX and halts; destination stays DOWN, routing/rank unsupported.
Nine host tests PASS, including actual C helper with injected MMIO failures;
A53 ELF builds PASS. These do not prove physical TSC continuity or remote reset.
Firmware build evidence aux-split-reset-firmware-build-2026-10-15.json.
No hardware accessed or state changed in this stage. Next extend combined-board
session acceptance/hash binding and run native master reset after external
handshake under all shared leases, restoring both baselines. Remote TTL pending.

### 2026-10-15 — external native Kasli ResetRequest/ResetAck physical PASS

Combined bounded session PASS under Genesys plus all three Kasli locks. Exact
KASLI03 DNA0048458a64b04854, USB001:019; SRAM-only master runtime as previously
qualified. Genesys split-reset bit500206ab and reset firmware0f1ad0c loaded.
Cold PHY/queue release confirmed; external echo and actual TSC load/ACK count1.
Two standard counter/RPC kernels called native core.reset after link setup:
two hardware-confirmed queue resets and two genuine upstream AUX ResetAck
replies. TSC-load count stayed1; master reset-error count0 before and after.
One echo,138 DOWN replies,zero send/RX errors; two routing/rank drops expected.

This proves native reset/ACK interoperation and the observed split reset path,
not measured absolute TSC offset, jitter or deterministic latency. Continuous
TSC and output-state preservation have RTL simulation evidence; count1 alone
is not a physical waveform measurement. Routing/rank and remote TTL remain
NOT_VALIDATED; destination intentionally DOWN.12 host controls PASS, including
missing-ACK/new-master-error rejection. Source/hash guard binds reset firmware.

Kasli full-checker identity/EEM/GTP/SFP and23-register internal125MHz profile
restored PASS (69.645s clock restore). Genesys normal dual-CPU core restored
192.168.2.3; physical TTL/DMA/analyzer/MonInj and Ethernet checks PASS. No
flash/SD/OTP/Genesys Si writes. All leases released. Full raw evidence under
evidence/kasli03-external-reset-2026-10-15. Next implement and test bounded
upstream routing/rank state before advertising readiness or remote TTL.

### 2026-10-15 — real Kasli → DRTIO → Genesys TTL loopback PASS

Implemented fixed direct rank1/destination1 leaf routing/readiness using native
upstream AUX RoutingSetPath/Rank/Ack and DestinationOk packets. Paths store the
local-hop predicate; only destination1 is eligible, after valid path/rank,
actual TSC load, PHY/queue release and no sticky fault. No repeaters/forwarding.
Firmware --external --tsc --reset --dio SHA5b7334559f7db98266c5c593d2843204c0288e1598319e560eac418908fe647c;
reused qualified split-reset bit500206ab.16 host policy/acceptance controls PASS.

Physical full session PASS. Native Kasli log [DEST#1] destination is up. Two
standard artiq_run kernels execute examples/kasli_drtio_dio.py on Kasli, global
channels0x10000/JB1 out and0x10001/JB2 in. Each schedules eight10us pulses at
100us intervals and reads exactly eight rising timestamps through external
DRTIO, all seven spacings100000mu, ninth read empty. Both print
DRTIO_DIO_PASS8 100000. No new master reset/sequence/collision/busy/buffer/TSC
errors. Two preparatory native resets also PASS. Simple PHY physical resolution
8ns; absolute phase,jitter and deterministic link latency NOT_MEASURED.

First attempt reached destination-UP but NAC3 rejected legacy delay syntax
before TTL execution. Corrected core.delay,float pulse duration,parallel-variable
declaration passed static artiq_compile, then final hardware acceptance. Both
raw sessions retained separately. In final raw results legacy remote_drtio
NOT_RUN is generic inherited metadata; acceptance.json clarifies actual DIO
PASS. Reporter corrected for future sessions without rewriting raw evidence.

Kasli diagnostic and internal125MHz clock profile restored PASS; Genesys normal
core192.168.2.3 restored with local TTL/DMA/analyzer/MonInj and Ethernet PASS.
All four shared locks covered load/test/restore and are released. No flash/SD/
OTP/Genesys Si writes. Evidence kasli03-external-dio-final-2026-10-15; instructions
diagnostics/drtio/DIO_EXPERIMENT.md, database examples/device_db_kasli_genesys.py.
Next safe scope: more pulse patterns/error controls and DRTIO stability, then
measured phase/deterministic latency and remaining satellite services.

### 2026-10-16 — external DRTIO varied pulse stability PASS

Two normal Kasli kernels PASS,4096 measured physical JB1/JB2 edges from2048
pulses in256 drained batches. Four width/period pairs800/16000,8000/40000,
10000/100000,30000/250000mu; every high width and rising interval exact.256
empty final reads,eight native core.reset invocations within stability kernels.
No new master RTIO/reset/buffer/TSC or firmware errors.18 host controls PASS;
NAC3 static compilation PASS. Not saturation/maximum throughput qualification.

First session refused JTAG connection before any programming; restoration also
could not connect, so its FAIL record is retained (no board writes occurred).
Old hw_server container absent; another thread's Vivado container occupied its
old172.17.0.2 address. Under shared locks started Genesys-filtered hw_server
34e5dd105b4c at172.17.0.3:3121, leaving other container untouched. This endpoint
supersedes stale address examples until rediscovery. New session passed all
load/test/restoration checks. Kasli diagnostic/125MHz profile and Genesys normal
192.168.2.3 localTTL/DMA/analyzer/MonInj/Ethernet restored PASS. No flash/SD/OTP/
Genesys Si writes. Evidence kasli03-external-stability-v2-2026-10-16. Next genuine
link DOWN/retraining/new-TSC-ACK/UP and repeated DIO, separately from RTIO reset.

### 2026-10-16 — forced GTH reset / external DRTIO recovery PASS

Two bounded Genesys-only monitor_reset assertions1000ms, without PS/PL reload
or Kasli reset. Each native master log gained exactly one LINK#0 DOWN, one link
initialization-completed and destination1 UP. Each new reset epoch emitted one
actual-load AUX_TSC ACK count1; no TSC rejection or new reset/RTIO/buffer/TSC
errors. After each recovery two standard kernels measured8 rising edges at
100000mu spacing. Four post-recovery kernels PASS in total. Separate baseline
DIO and all cycle logs retained, so stale UP or old handshake cannot pass.
19 host tests PASS including missing fresh ACK/transition negative controls.
This is transceiver-reset recovery, not cable-removal or phase/jitter proof.

Kasli full-checker + internal125MHz clock restored PASS. Genesys normal local
core192.168.2.3 restored; TTL/DMA/analyzer/MonInj and ICMP/identity/TCP echo PASS.
All Genesys/all-Kasli locks held across entire session and released. No flash/
SD/OTP/Genesys Si writes. Evidence kasli03-external-recovery-2026-10-16. Next
integrate native distributed-DMA memory reader/CRI ownership and trace protocol;
current satellite image has no DMA engine. Upstream reuse map in DIO_EXPERIMENT.md.

### 2026-10-16 — optional satellite DMA backend offline PASS

Continued existing port: SatelliteBackend optional dma_membus reuses qualified
M-Labs AXI DMA adaptation and upstream CRISwitch. Default DIO backend has no
DMA instance/change to its direct packet path. Native packet->DMA->packet->DMA
quiescent ownership, actual SED/TTL edges, fine3 and nonzero time offset PASS.
Stale trace raises native underflow; error clear and next trace recover without
phantom output. AXI response queues fully drain at completion. Measured519–520
cycles; initial400-cycle test deadline was too short, final bounded deadline1500.

Two DMA tests PASS on Piotr1461cf9 and two on contemporary486e8f8. Existing7 SED
and3 split-reset tests PASS (14 methods across both source variants). Standalone
--dma --fine-ts-width3 HDL generation PASS. No Vivado or hardware access; no PS
CDC/trace protocol claim. Native switch remains firmware-managed; only idle
transaction-free handoffs tested. Active DMA/link/queue reset and simultaneous
packet requests remain unqualified and must be rejected/quiesced before use.

Important integration findings: AXI64-bit/16-beat reader needs128-byte trace
alignment, unlike current satman ALIGNMENT64. Recovered RX can stop; resetting
an AXI reader with outstanding PS reads is unsafe. Next provide running-clock
memory-side isolation/CDC and explicit quiescence, then native AUX trace storage/
status before physical DDMA. Qualified board baselines remain unchanged.
Evidence satellite-dma-offline-2026-10-16; detailed scope/reproducer
 diagnostics/drtio/SATELLITE_DMA.md. No flash/SD/OTP/Si writes or board probes.

### 2026-10-16 — DMA running-clock drain + raw CDC offline PASS

New DMAMemoryGuard reuses existing AXI DMAReader, drains all accepted bursts
on abort independently of blocked consumer, and permits next address epoch
only after completion. No AXI reset/abandoned read on RX loss. New DMARawCDC
uses native AsyncFIFOBuffered with coordinated FIFO reset and read-reset output
for future decoder/CRI. First short-reset test exposed16 phantom zero words;
fixed by seven RX reset edges plus synchronized reset/ready acknowledgements.

9 tests PASS on Piotr and9 contemporary upstream: normal/early abort, delayed
AR/R, SLVERR/restart, stalled FIFO, faster/slower RX, single-sys-edge reset,
and actual RX clock-driver pause in simulator while AXI continues/drains. Resume
contains only new address data; accepted AR and completed RLAST counts match.
Standalone HDL emission PASS. Functional reset model only, not physical timing.
No Gray-bus constraints/PS target/decoder/CRI/AUX DDMA integration yet. Memory
sys must remain clocked/out of reset through done; FIFO reset requires paired
abort for interrupted trace. Qualified hardware images/baselines unchanged;
no board access or persistent writes. Evidence dma-memory-offline-2026-10-16.
Next connect native record decoder and CRIMaster in RX with coordinated abort/
completion/error reporting and queue ownership; then target and AUX trace layer.

### 2026-10-16 — asynchronous native DMA decoder/CRI/SED offline PASS

New AsyncSatelliteDMA composes guarded PS-clock reads, raw async FIFO with EOP,
and upstream RecordSlicer/TimeOffset/CRIMaster in RX. Native terminator triggers
memory drain, explicit final token flushes decoder, stable completion/error
payload crosses back with extra settling before capture. Byte base/time offset
latched at start; alignment and busy starts rejected.64-bit interface enforced.
SatelliteBackend external dma_cri option supplies native CRISwitch; default DIO
path unchanged. No hand-written trace decoder replaces upstream code.

6 engine tests each Piotr/current PASS (4 complete paths+2 admission), extra
width rejection PASS,9 memory and7 SED+3 reset regressions PASS. Actual SED/TTL
fine3 events and offset replay, native underflow timestamp/recovery, AXI error/
recovery, faster/slower clocks qualified in simulation. Abort case first admits
future CRI events, pauses RX driver, drains memory on sys, holds consumer reset
and asserts RX rtio_reset_request into real SED, then resumes with no cancelled
edges and a successful new trace. Cannot undo already-fired output transitions.

Standalone --engine HDL PASS. No physical timing/Gray constraints/CSR/PS target/
AUX trace service or HW access. sys must stay alive through engine.done; external
fault/abort detection required. Trace bounds/record validation/prefetch padding/
watchdog and concurrent ownership policy remain necessary before live use.
Done is admission/drain completion, not elapsed trace duration. Evidence
 dma-async-engine-offline-2026-10-16; SATELLITE_DMA.md updated. Next map hardware
control/status and PS memory interface with checked CDC constraints, then native
AUX trace upload/playback/status. Existing board baselines unchanged.

### 2026-10-16 — bounded DMA PS AXI/CSR peripheral offline PASS

New DMACSR bank4 base0xa0002000: address49,time_offset64,max_bursts32,watchdog32,
start/abort/idle-clear,active/pending/reject and stable error/channel/timestamp/
accepted/completed status. Real AuxPS32-bit AXI bridge/MiSoC bank exercised.
Default immutable arena0x22000000–0x22200000; start rejects alignment/window,
max_bursts<4 or beyond arena,zero watchdog,fault,busy or unacknowledged result.
Multiword fields are MSW-first. Result cannot be overwritten until idle clear.
Fault defaults asserted. Shadow writes do not mutate an accepted trace.

Memory guard now bounds native128-byte reads, reserving3 final request slots
while terminating/draining. Fourteen limit/queue subcases PASS on each source:
limits1,2,3 rejected without AR;4,5,16,32 fit bounds and all RLAST counts equal
accepted AR. Budget fault aborts decoder/SED path and clears only for idle new
epoch. Watchdog requests abort and waits for memory drain, never fakes completion.

4 CSR cases each Piotr/current PASS plus PS busy/clear/shadow case PASS;9 memory
regressions and7 current full-engine regressions PASS.64-bit underflow timestamp
snapshot, pending-result protection, preflight rejection with no reads,
watchdog/restart and missing-terminator budget/restart proved. CSR tests use a
controlled-status CRI target; physical SED/TTL is separate existing qualification.
Standalone peripheral HDL and exact map generated PASS. No board access.

Not yet connected to Genesys PS pins/GT/backend, no physical CDC constraints,
Vivado or hardware claim; AUX DDMA trace allocation/validation still missing.
Read window must include prefetch/drain padding; large valid traces near window
end may exhaust a conservatively bounded allocation. Existing qualified board
baselines unchanged. Evidence dma-csr-offline-2026-10-16. Next connect existing
HP0 read port and target backend/owner/reset, add exact Gray/bundled constraints
and qualify generated/routed artifacts before volatile bring-up.

### 2026-10-16 — optional DMA Genesys target HDL and transport tests PASS

Added --satellite-dma target: checked PS HP0 AXI wiring, DMACSR bank4 at
0xa0002000, always-running sys memory guard and recovered-RX decoder domain.
Native CRISwitch ownership follows synchronized active level after launch;
abort reaches actual SED queue reset while leaving PHY/TSC running. Link/reset/
TSC/error fault conditions gate launch and abort active DMA. Firmware still
must serialize packet traffic and DMA ownership; no concurrent traffic claim.

Two new transport tests each Piotr/current PASS. Native RX-clock command source
proves first TTL edge, cancellation of queued future low transition, preserved
high/TSC and successful later low event/packet-owner return. Incomplete DMA
connections rejected. Initial Python direct one-cycle pulse test lost commands
in aliased simulator clocks; replaced with an RX-register single-command source.
Generated full target HDL/map PASS:383 first-stage bits,10 Gray buses. Physical
DMA constraints pending; generated Vivado script fails closed until added.
No Vivado/HW qualification or board access in this stage. Evidence
satellite-dma-target-offline-2026-10-16. Next exact Gray/bundled constraints,
routed timing checks, then bounded volatile bring-up and AUX DDMA service.

### 2026-10-16 — satellite DDR DMA Vivado/CDC implementation PASS

Optional satellite-DMA target now has exact generated-HDL CDC constraints:
2x5-bit FIFO Gray pointers and64/2/24/64-bit held offset/error/channel/timestamp.
Held sources are explicitly preserved, including constant TTL-target bits.
All164 new data synchronizer endpoints are excluded from the general first-
stage false path, with8ns datapath maximum delay and8ns bus skew. Missing HDL
source/assignment/width fails generation.383 first-stage bits retained exactly.

Vivado2025.2 build-vivado/satellite-dma-route-v3-2026-10-16 PASS, bitstream
3ee1173c22e578f2c4e7d9ec8dc73de258c291ea6e1733d098e7abc135d8396c.
WNS1.416ns/WHS0.003ns,14/14 bus-skew groups PASS (10Gray+4held).
Routed checker independently finds all164 timed endpoints, each with8ns
requirement/nonnegative slack; minimum slack7.157ns. No missing/false-pathed
endpoint can qualify. Final checker binds checkpoint/HDL/map/manifest/TSV by
hash; modified HDL hash negative rejected. Default qualified DIO build still
passes its original8-group checker. Current-upstream HDL generation and twelve
missing-assignment negative cases across legacy/current HDL passed.

Initial attempt hit unsupported collection commands in Vivado Tcl; replaced
with standard concat/foreach/lsearch. A cache path absent in the failed build
was rejected before Vivado; reused original existing shared cache. Negative
false-path test exposed Vivado returning a path with nonnumeric requirement;
checker now explicitly rejects missing/nonnumeric timing before arithmetic.
Build wrapper runs routed checks before accepting a DMA image. Reports/hashes
are under evidence/dma-cdc-implementation-2026-10-16.

No board programming/reset/network/UART access or persistent writes. This is
routed FPGA implementation qualification only: DDR-to-RTIO hardware playback,
AUX DDMA trace upload/validation/allocation/status and concurrent ownership
policy remain unqualified/missing. Normal board baselines untouched. Next
bounded volatile DDR-DMA playback/abort test under all shared device locks,
then native AUX DDMA firmware integration and standard Kasli experiment.

### 2026-10-16 — physical DMA-image cold-release failure reproduced/fixed in RTL

Hardware attempts used routed DMA bit3ee1173c... under all four shared board
leases. First stopped at Kasli netboot TCP timeout; both boards restored PASS.
A separate Kasli-only netboot isolation passed3 TCP connections/MAC identity.
One full retry with unchanged limits passed netboot/runtime/management and
counter kernels, but Genesys AUX firmware failed startup before cold release,
TSC exchange or DIO. No DMA trace/playback ran. Both boards restored PASS:
Kasli full checker+reviewed volatile clock baseline, Genesys normal local
TTL/DMA/analyzer/MonInj/Ethernet192.168.2.3. No flash/SD/OTP/Genesys Si writes.

Root cause: DMACSR forwarded readiness fault to engine.abort even while idle.
No observed TSC is a launch fault; it therefore held the DMA SED reset high.
Firmware waits for RTIO reset release before enabling TX needed to receive
TSC: circular cold-start dependency. Regression using actual AuxPS/SED and
bank4 PS AXI reproduces FAIL before fix. Gate readiness-fault abort by active
DMA epoch; admission still rejects a faulted idle launch with no AXI reads.
Cold-release +5 existing CSR tests PASS each Piotr/current; additional injected
active fault AFTER accepted AR still aborts/drains and next trace recovers on
both sources. Do not reuse old routed DMA bit for further live bring-up.

Firmware builder explicitly excludes the separately owned DMA bank from its
single-word AUX header. Rebuild before adding failure diagnostics produced the
identical qualified5b733455... ELF. Added cold-release failure register dump;
new firmware build PASS with source/map hashes. New Vivado build is RUNNING at
build-vivado/satellite-dma-cold-release-route-2026-10-16 (25min timeout,
build/dma-cold-release-vivado-session-2026-10-16.log). No source/helper edits
until it finishes. Repeat physical cold release/DIO before arming DDR DMA.

Prepared host-armed DMA diagnostic (NOT_RUN): actual PL DMA trace includes
input gate and4 TTL pulses; standard Kasli kernel reads8 physical timestamps.
Synchronous RPC only fills/reads back bounded DDR window and starts CSR engine
under inherited parent lease. It is explicitly not native AUX DDMA. Native
RecordSlicer decodes the exact bytes on both sources; negative timestamp/arena
checks and experiment compilation PASS. Integration into guarded external
wrapper and physical playback remain pending. Abort-to-packet handoff remains
unqualified; do not interpret active-fault controlled-CRI tests as that proof.
Evidence dma-cold-release-offline-2026-10-16 and kasli03-dma-idle[-v2]-hardware-
2026-10-16 / kasli03-netboot-isolation-2026-10-16. Next finish fixed build,
restore cold-release/DIO acceptance, then host-armed DDR-to-RTIO diagnostic.

### 2026-10-16 — corrected DMA image cold release/DIO hardware PASS; read prefetch fixed offline

Cold-release imagee0fd4389788c228808b170f567424728e3b0c6540e7c0929af2e97c18a1c61b1
build PASS: WNS2.486/WHS0.007ns,14bus-skew groups,164timed DMA endpoints,
minimum DMA slack7.319ns. Physical AUX cold release/TSC load, native resets
and two standard Kasli DIO kernels PASS (8 rises each,100000mu spacing).
Both boards restored/checked PASS. Evidence kasli03-dma-cold-release-hardware.

Added opt-in host_dma_session guarded stage: previous successful physical
cold/DIO/restore proof must bind exact bit+firmware. Failed proof negative
rejected offline. Existing all-board parent leases cover host RPC/DAP DDR
access and native Kasli input capture. Native AUX DDMA remains absent.

First DDR attempt failed with generic status; expanded diagnostic captures full
configuration and result before rejecting. Instrumented repeat:2048-byte DDR
readback PASS; address570425344, offset75936927240, max_bursts16,
watchdog134217728 readback PASS; active0,pending1,reject0,error65,channel0,
timestamp0,accepted1,completed1,RTIOreset1,PHYreset0,async-errors0,reply-fault0,
TSC-loads1. No physical DMA pulse acceptance. Both attempts restored normal
Genesys/Kasli and reviewed volatile clock profile PASS. No persistent writes.

A70-request-acceptance AXI model reproduces identical65 on a short trace:
unbounded upstream AR prefetch exhausts cumulative budget before terminator
reaches decoder. Added4 outstanding credits around unchanged reused reader;
accepted RLAST returns credit. Budget/window unchanged; drain/EOP remain native.
Short and exact host-byte trace now complete with no budget error in simulation;
CRI monitor moved to RX to avoid double sampling on faster sys clock. New
regressions check outstanding<=4 throughout. Full final source suites running;
new Vivado build RUNNING at build-vivado/satellite-dma-credit4-route-2026-10-16,
25min timeout/log build/dma-credit4-vivado-session-2026-10-16.log. Do not edit
running build/RTL/qualifier helpers. Next qualify build, repeat physical cold/
DIO for new bit hash, then host-armed physical DDR DMA. Post-abort handoff and
native AUX DDMA upload/allocator/validation/status remain unqualified/missing.

Final prefetch regressions2026-10-16:26 tests each Piotr/current PASS,
including14 read-budget subcases each. Credit4 Vivado remains RUNNING;
no physical DDR-DMA success claimed. Evidence dma-prefetch-offline-2026-10-16.


Credit4 routed implementation completed2026-10-16: PASS, bit SHA256
40dac1f7a5875d015f6df00aefcaa618204ffc86d7f95280d9f636a9d337568c.
All164 DMA CDC endpoints have numeric8ns requirements, minimum slack7.265ns;
artifact-bound routed CDC and top-build checks PASS. Physical cold release,
TSC/reset and two8-rise DIO kernels PASS with this exact bit/firmware;
Kasli checker/volatile clock profile and Genesys normal runtime/TTL/debug/
Ethernet restoration PASS. Evidence kasli03-dma-credit4-idle-hardware-2026-10-16.
Guarded host-armed DDR playback session started only after that proof; its
physical result is separate from this idle qualification.


Physical DDR DMA credit4 session2026-10-16 PASS:2048-byte exact DDR readback,
accepted1/completed1,error0,no rejection/reset/async/reply faults. Standard
Kasli kernel captured4 physical pulses/8 edges, width8000mu, period80000mu,
first_delta1000120mu. Budget16 bursts unchanged. AUX/TSC/native reset and
both DIO kernels also PASS. Both boards and reviewed Kasli volatile clock
profile restored/validated PASS; Genesys normal local TTL/CoreDMA/analyzer/
MonInj/Ethernet PASS at192.168.2.3. No flash/SD/OTP/Genesys Si writes.
Evidence kasli03-ddr-credit4-hardware-2026-10-16/results.json. Host RPC/DAP
uploads and arms; native AUX DDMA remains MISSING, post-abort packet handoff
and absolute phase/jitter/deterministic-link latency remain NOT_QUALIFIED.
Next implement bounded native AUX upload/allocation/validation/playback/status
against upstream packet definitions, with offline negative tests first.


DDMA upload policy2026-10-16 offline PASS: single bounded2048-byte staging
window, source/ID ownership, upstream first/last bits,1536-byte payload limit,
conservative17-byte destination1 TTL records and zero speculative padding.
ASan/UBSan native tests PASS (fragmentation/truncation/bounds/fields/ownership/
busy/max-size/recovery). Not linked into AUX firmware; no HW accessed.
Next upstream-codec DDMA C ABI + packet vectors, then actual upload/cache/
CSR playback/status integration. Physical prior DDR DMA remains host-armed.


DDMA codec ABI2026-10-16: unchanged current upstream packet codec wrapped for
all7 DDMA types, full fields/CRC/padding and pre-parse upload bounds/status.
Host tests PASS including truncation/CRC/max payload and Rust/C layout. A53
build PASS; not loaded. Legacy scalar decoder rejects DDMA explicitly;
service dispatch/store/cache/CSR playback/status integration remains pending.
No HW access. Evidence ddma-codec-offline-2026-10-16; next service integration.


DDMA dispatcher2026-10-16 offline PASS: checked requests -> bounded store ->
reply/status fields, ownership/readiness/time-overflow guards and slot held
through successful status transport. ASan/UBSan host tests use mock admission;
no hardware/backend/cache/CSR integration or physical recovery claimed.
Next firmware checked decode dispatch plus bounded actual backend/status poll.
No HW accessed; normal restored baselines unchanged.


DDMA backend2026-10-16 offline PASS: actual-address DDR/cache/CSR adapter,
MSW-first64-bit config/readback, bounded accepted-counter polling, positive
future-time guards and sticky ambiguous-admission fault. ASan/UBSan mocked IO
PASS; AMD cache/MMIO binding cross-compile A53 PASS;15 CSR offsets match credit4
map. No live dispatch/HW access. Identified missing live TSC snapshot CSR;
TSC-load count cannot establish future deadline. Next implement snapshot/CDC
and tests before enabling AUX playback. Evidence ddma-backend-offline-2026-10-16.


TSC snapshot2026-10-16 RTL/HDL PASS: DMA-only appended request/busy/valid/value
CSRs, coherent64-bit native full_ts transfer through async FIFO, common endpoint
reset invalidates old data.2 asynchronous snapshot tests +2 current DMA transport
regressions PASS; top HDL/map generation PASS. Physical FIFO CDC constraints/
checker not yet extended: build_top refuses new snapshot map before Vivado.
No new bit/firmware/HW access; prior restored credit4 evidence remains valid.
Next exact snapshot FIFO constraints/routed qualification, then bounded firmware
snapshot/time callback and DDMA dispatch. Evidence tsc-snapshot-offline-2026-10-16.


Snapshot CDC2026-10-16 offline PASS: generated HDL exact8 groups/170 endpoints,
including both3-bit snapshot FIFO Gray pointers; all excluded from generic false
paths and constrained8ns maxdelay/skew. Missing endpoint/wrong width negatives
PASS. Routed checker and top checker require8/170 and16 skew groups for this
map, retain old6/164 support. Vivado RUNNING satellite-dma-tsc-route-2026-10-16,
1500s bound, log build/tsc-snapshot-vivado-session-2026-10-16.log. No HW access.
Do not edit running RTL/build/checker helpers. Next inspect implementation and
fix failures if any, then bounded snapshot firmware callback/DDMA dispatch.


Snapshot route2026-10-16 PASS: bit860bb0e5...,8groups/170 individually timed
endpoints,8ns requirement/minslack7.153ns,16skew groups PASS. Bounded firmware
reader added: native snapshot + conservative age allowance, ordered64-bit CSR,
load epoch/readiness guards, timeout100polls/100us. Host ASan/UBSan PASS; CNTPCT/
CNTFRQ age binding A53 compile PASS. No HW accessed/new firmware loaded.
Evidence tsc-reader-offline-2026-10-16 and tsc-snapshot-build-2026-10-16.
Next build snapshot probe firmware, exact-new-bit guarded cold/DIO/snapshot
qualification, then actual AUX DDMA dispatch/status integration.


Physical TSC snapshot2026-10-16 PASS: exact newbit860bb0e5..., snapshot-probe
firmware,4 monotonic fine3 samples; upper-age allowances10000/8066/7800/7800mu.
AUX/TSC/reset +2DIO kernels PASS. All4 shared locks held through both board
restorations PASS; Genesys normal TTL/CoreDMA/analyzer/MonInj/Ethernet PASS at
192.168.2.3. No persistent/Genesys Si writes. Evidence kasli03-tsc-snapshot-
hardware-2026-10-16. Native AUX DDMA still not dispatched; next wire checked
packets to service/backend/live-time/status and test full offline flow first.


Native AUX DDMA wiring2026-10-16 BUILD/OFFLINE PASS, HW NOT_RUN: opt-in --ddma
routes checked packets into store/service, actual DDR/cache/live-time/CSR start,
native reply/status sends and bounded completion poll. Exact immutable maps
required. Host upstream-codec->C-service wire flow PASS with mocked admission;
4 ASan/UBSan policy suites PASS; A53 ELF build PASS. Native service remains
blocked in external_session until dedicated guarded experiment qualification.
No HW accessed. Next standard Kasli distributed-CoreDMA experiment/guarded stage
with exact upload/status evidence and physical8-edge loopback, then restoration.
Evidence native-ddma-offline-2026-10-16. Abort/transportfault fail closed; no
post-error reuse or production/general DDMA claim.


Native DDMA physical attempt2026-10-16: standard CoreDMA example compiles;
exact native-service firmware idle AUX/snapshot/reset/DIO qualification PASS,
both restored. Playback attempt FAIL: Kasli connection closed unexpectedly;
no satellite DDMA packets logged, no physical native-DMA proof. Cause unknown.
Both restorations/normal local TTL/DMA/debug/Ethernet PASS. Added parent UART
finally drain under existing leases before restoring SRAM, to capture master
panic on next bounded diagnostic attempt; fix not yet physically exercised.
Proof-negative tests PASS. Evidence kasli03-native-ddma[-idle]-hardware-2026-10-16.
Next capture master failure and resolve software issue; do not mask failure.


Native DDMA master failure diagnosed2026-10-16: captured UART kernel panic
ptr%64 assertion ksupport442. Actual kernel RV32 callsite expects NAC3 headered
24-byte tuple (address16,flag20), old ksupport returns16-byte C tuple(address8,
flag12). Optional --nac3-dma-abi overlay prepared in isolated Kasli source;
header/zero-init/size assertion mirror proven A53 bridge. RV32 C layout PASS.
Full runtime compile RUNNING build/kasli03-dma-abi-2026-10-16,900s bound/log.
No fixed-runtime HW test; previous attempt failed before satellite DDMA traffic,
both normal baselines restored PASS. Next finish compile and compare ABI headers,
then guarded test of new master runtime. Keep all alignment/error checks.


Native distributed CoreDMA2026-10-16 physical PASS. Corrected Kasli tuple ABI
runtime built with128KiB ROM; first64KiB attempt overflowed; mem.rs/csr.rs/
regions.ld byte-identical to qualified BRAM image. Runtime SHAf0b53c4c... .
Native AUX upload/playback/status(error0)/erase succeeded ID1076235456.
Standard Kasli CoreDMA kernel captured8 physical JB edges: width8000mu,
period80000mu,first_delta1000120mu; no host DAP upload/arming. Snapshot/reset/
2DIO and both restores PASS; normal Genesys TTL/DMA/debug/Ethernet PASS at
192.168.2.3. All4 leases held; no persistent/Genesys Si writes. Evidence
kasli03-native-ddma-fixedabi-hardware-2026-10-16 and kasli03-dma-abi-build-2026-10-16.
Native DDMA PARTIAL: single-slot TTL subset. Next physical repeated playback/
replacement/erase/reupload/fragmentation; abort recovery and general RTIO still
unqualified. Original/reference source checkouts preserved.


Native DDMA lifecycle2026-10-16 physical PASS:3 trace uploads,9 plays (6handle),
72 edges/36pulses. Width/period8000/80000,16000/120000,24000/160000mu;
first_delta1000120mu all9. Replace existing name +erase/reupload +finalerase
PASS, exact AUX upload/3play-status/erase order per phase,9error0 statuses.
All3 reused ID1076235456; measured waveform changes prove updated contents.
Parser negatives PASS. Existing bit/firmware/master runtime unchanged. AUX/
snapshot/reset/2DIO and both restores PASS; local Genesys TTL/DMA/debug/Ethernet
at192.168.2.3. No persistent/Genesys Si writes. Evidence kasli03-native-ddma-
lifecycle-hardware-2026-10-16. Next offline long-trace budget tests then native
fragmentation; abort/phase/general RTIO remain unqualified.


Long native DDMA2026-10-16 offline boundary:4-credit image fails1020-byte trace
with65 before terminator; no physical long upload attempted.2-credit guard now
passes1020-byte/60-record trace,16burst/2048B window unchanged. Payload limit
reduced1536->1024 (whole17B max1020);1530B rejected by store, RTL injected1530B
still proves budget/drain/recovery. Current CSR10+engine/CDC17 PASS; initial
Python recovery-test local variable error fixed/retested. C ASan/UBSan and real
codec1010+10 fragment reconstruction PASS; new A53 firmware build PASS. No HW.
Vivado RUNNING satellite-dma-credit2-route-2026-10-16/1500s; log build/dma-credit2-
vivado-session-2026-10-16.log. Piotr2boundary cases RUNNING. Freeze active build/
RTL helpers. Next route qualification/new exact cold-DIO proof then physical
fragmented29pulse test. Previous short lifecycle hardware baseline unchanged.

Piotr boundary regressions2026-10-16:2/2 PASS (1020B completion,1530B bounded error/drain/restart). Vivado credit2 still RUNNING; no new bit/HW qualification.


Credit2/native fragmented DDMA2026-10-16 physical PASS. Route bit0c8fcc5c...,
8CDCgroups/170endpoints minslack7.228ns,16skew groups PASS. Exact new bit/fw
idle AUX/snapshot/reset/2DIO+restoration PASS, then standard CoreDMA1020B upload
First1010/Last10 crossing record boundary, both upload ACK/playback/error0status/
erase PASS ID1076235456. Physical29pulses/58edges,width8000mu,period16000mu,
first_delta1000120mu; no extraedge/hostDAP. Maximum whole17B trace under1024B
policy, unchanged16burst/2048B window.3 parser/preflight tests PASS. Both
sessions restored normal Kasli/clock and Genesys local TTL/DMA/debug/Ethernet
PASS192.168.2.3; all4locks; no persistent/Genesys Si writes. Evidence ddma-credit2-
build-2026-10-16,kasli03-credit2-idle-hardware-2026-10-16,kasli03-native-ddma-
fragment-hardware-2026-10-16. Next long-handle/replacement and bounded invalid
upload tests; abort/generalRTIO/phase/jitter remain unqualified.


Native long DDMA lifecycle2026-10-16 physical PASS:3 fragmented1020B uploads,
6packets1010/10;9plays (6handle),522edges/261pulses. Width/period4000/16000,
6000/20000,8000/24000mu;first_delta1000120mu all9. Replace/erase/reupload PASS;
18success replies+9error0status in required order.4parser/preflight tests PASS.
New malformed-upload C policy ASan/UBSan PASS:0mockstarts on invalid inputs,
valid recovery2starts; physical malformed traffic NOT_RUN. Both board restores/
normal Genesys TTL/DMA/debug/Ethernet PASS192.168.2.3. All4locks; no persistent/
Genesys Si writes. Firmware/bit unchanged. Evidence kasli03-native-ddma-long-
lifecycle-hardware-2026-10-16,ddma-reject-offline-2026-10-16. Next abort-to-packet
handoff audit/RTL recovery tests; current firmware abort remains fail-closed.


Abort handoff2026-10-16 RTL PASS: reproduced sticky error holdingSED reset;
active-only pulse negative under actual RX clock pause reproduced2 canceled
outputs firing. New held request/RX8-reset-edge ACK/return-to-zero handshake
preserves error telemetry, exposes recovery busy through CSRactive, rejects
starts/clear during recovery. Native packet pulse afterabort withoutsuccessful
newDMA, no cancelededges, AR/RLAST conservation, PHY/TSC preservation PASS.
Final exact-owner tests2 each current/Piotr PASS; current24engine/CDC/CSR/cold
regressions PASS. No HW access/newpolicy. Vivado RUNNING satellite-dma-abort-
handoff-route-2026-10-16/1500s, log build/dma-abort-handoff-vivado-session-
2026-10-16.log. Freeze active RTL/build helpers. Next implementation qualification
then bounded guarded hardware diagnostic; native firmware remains fail-closed
and AUX fault mapping/production recovery still require review.


Abort-handoff implementation2026-10-16 PASS: Vivado routed bit21c187cb...,
8 CDC groups/170 endpoints,8ns requirements, minimum slack7.206ns. No hardware
access. AUX error ABI audit found raw CSR values incompatible with native
master: CRI underflow4/unreachable8 must become AUX1/2. Firmware now maps
0/4/8/12 to0/1/2/3; any internal/unknown error terminates optical service
without sending a status the current master could mistake for success. This
retains fail-closed behavior; does not implement production abort recovery.
Exhaustive256 byte values plus unknownbit256 ASan/UBSan PASS; actual A53/Rust
firmware build PASS ELF668ca20c... . Existing success-only physical results
remain valid; new bit/firmware and physical faults NOT_RUN. Evidence
ddma-status-map-offline-2026-10-16. Next guarded fresh-image idle qualification
and normal native DDMA regression before any bounded physical abort test.


Abort-handoff image2026-10-16 physical regression PASS: fresh bit21c187cb...
and mapped-status firmware668ca20c... first passed guarded idle qualification
(native reset2, physical DIO2x8pulses, TSCsnapshot4), then native long DDMA
3fragmented1020B uploads/9plays/6handles/522edges PASS. All9first_delta1000120mu;
width/period4000/16000,6000/20000,8000/24000mu. No new AUXsend/RX/masterreset
errors. Both sessions restored Kasli diagnostic/clock and Genesys normallocal
TTL/DMA/analyzer/MonInj/Ethernet PASS192.168.2.3. All4sharedlocks held through
restoration. No flash/SD/OTP/GenesysSi writes. Evidence kasli03-abort-handoff-
{idle,long}-hardware-2026-10-16. Physical abort/fault status injection NOT_RUN;
production error recovery remains fail-closed. Next prepare bounded host-armed
abort-to-native-packet diagnostic with canceled-output and postabort-DIO checks.


Physical abort test preparation2026-10-16 offline: short host trace can finish
before DAPabort, so added disabled-by-default1100-record/32768B fixture beyond
8x128 nominal SEDcapacity. Native RecordSlicer exact decode/terminator PASS
current and Piotr; host qualification now accepts exact6/164 or8/170 CDC
shapes with8ns/nonnegative slack and unchanged hash validation. Native AUX
1024B/16burst policy unchanged. No hardware access. Full-engine256burst
backpressure proof, guarded block-load/live-TSC/active checks and postabort
input rearm/no-edge+DIO experiment remain pending; detailed sequence in
SATELLITE_DMA.md. Evidence dma-abort-fixture-offline-2026-10-16.


Long abort fixture2026-10-16 full RTL PASS current/Piotr: actual nativeSED
backpressure after129 writes, activeDMA,20AR/18RLAST at abort (two outstanding),
256burst bound not exhausted. Abort exacterror1, no budget error, outstanding0,
AR/RLAST conserved; native packet pulse after recovery without newDMA/clear,
PHY/TSC preserved. No HW access; distant canceled-edge physical observation
NOT_RUN. Evidence dma-saturated-abort-offline-2026-10-16. Next integrate bounded
host-only blockload/active-abort/liveTSC/input-rearm wrapper before physical
qualification; nativeAUX1024B/16burst and failclosed policy unchanged.


Host abort integration2026-10-16 offline PASS: separate explicit host-only mode,
non-native snapshot firmware and exact prior idle proof required. Binary DDR
block/readback, liveTSC age/lead, active-before-abort/exacterror1/drain/epoch
checks; experiment rearms input, covers all canceled timestamps, then normal
packet pulse without reset/newDMA. Actual ARTIQ compile and fresh non-native
A53/Rust firmware build PASS;7tests include5executed mock-Tcl scenarios and
mode/proof rejection. No HW access. Evidence dma-abort-host-integration-offline-
2026-10-16. Next freshfirmware guarded idle qualification then physicalabort;
pausedclock/nativeAUXrecovery still NOT_RUN.


Physical host abort2026-10-16 PASS: fresh non-native snapshot fw4569379d...
first qualified idle/DIO/TSC on bit21c187cb... . Independent32768B host-only
start/abort: active1/accepted1/completed0 before, active0/pending1/error1/
accepted1/completed1 after, TSCepoch1 unchanged. All1100 futuretrace timestamps
observed after inputrearm:0edges; subsequent nativepacket2edges/8000mu without
newDMA/resultclear/core.reset PASS. Both sessions restored Kasli/clock and
Genesys normallocal TTL/DMA/analyzer/MonInj/Ethernet PASS192.168.2.3. All4locks,
no flash/SD/OTP/GenesysSi writes. Evidence kasli03-host-abort-{idle,physical}-
hardware-2026-10-16. Scope single runningclock hostabort; pausedclock/nativeAUX
faultrecovery NOT_RUN. Next independentrepeat then nativeAUX faultpropagation.


Independent physical abort repeat2026-10-16 PASS: images reloaded under all4
shared leases, reset/DIO/TSC prerequisites repeated. Preabort active1/accepted1/
completed0, sampled50195627976mu, offset76882906768mu, epoch1. Postabort
active0/pending1/error1/accepted1/completed1, epoch1 unchanged. All canceled
1100trace timestamps covered by rearmed input:0edges; subsequent packet pulse
2edges/8000mu without DMA restart/core.reset PASS. Both board restorations and
normal Genesys localTTL/DMA/analyzer/MonInj/Ethernet PASS192.168.2.3. No flash/
SD/OTP/GenesysSi writes. Evidence kasli03-host-abort-repeat-hardware-2026-10-16.
Two independent physical runningclock hostabort sessions now PASS. NativeAUX
fault-status propagation/recovery and pausedRX hardware tests remain NOT_RUN;
next nativeDDMA rejection/error handling, preserving existing failclosed policy.


Native oversize rejection2026-10-17 preparation offline PASS: new experiment
records62events/1054B (1010+44), neverplayback, unexpected-upload-success marker
is failure. ActualARTIQcompile PASS. ASan/UBSan policy boundary accepts1010,
rejects44, zeroinvalidmockstarts then validrecovery2starts PASS. Upstream upload
NACK propagates session error at recordstop (not assumed catchable kernel
exception); original diagnostic labels replydestination0, not remote1. No
firmware/HW changes. Next optin bounded expectedfailure wrapper with concrete
AUX/master evidence and validnative recovery. Evidence ddma-oversize-offline-
2026-10-17; physical NOT_RUN.


Native oversize rejection/recovery2026-10-17 physical PASS:1054B ID1076235456
first1010ACK/final44NACK, concrete upstream mastererror, no rejectedplayback.
New host session/same name/reusedID valid upload/playback/status0/erase and
physical8edges/8000width/80000period/firstdelta1000120mu PASS. Validexperiment
uses normalcore.reset; no reload/linkreset between negative/positive. Limit:
Python ConnectionResetError (upstream sessionclose), cleanupNACK logged for
alreadyinvalidated trace before recovery succeeds. Preserve both diagnostics.
6wrapper/parser tests including11negativecases PASS. Both boards restored
Kasli/clock and Genesys192.168.2.3 localTTL/DMA/debug/Ethernet PASS; all4locks;
no persistent/GenesysSi writes. Evidence kasli03-native-ddma-rejection-hardware-
2026-10-17. Next structured hosterror/idempotent rejectedcleanup audit; runtime
faultstatus and pausedRX hardware remain NOT_RUN.


Rejected cleanup2026-10-17 offline PASS: invalidation retains only source/ID
marker with zero payload; matching repeated removeACK, wrongsource/ID/busyNACK,
no playback, newFirst removes staleidentity. Four ASan/UBSan suites and fresh
A53/Rust build PASS. No HW access; newfirmware idle/physicalcleanup NOT_RUN.
Evidence ddma-rejected-cleanup-offline-2026-10-17. Master audit: structured
DMAError requires coordinated recordstop reply in mailboxproto/runtime/ksupport;
not solved by ACKing failed upload. Next freshfirmware qualification and repeat
rejection/recovery without eraseNACK, then isolated mastererror overlay.


Rejected cleanup2026-10-17 physical PASS: freshfw18a99107... idle/reset/DIO/TSC
qualified, then1054B1010ACK+44NACK, matchingID1076235456 cleanupACK, valid
upload/playback/status0/eraseACK;8physicaledges/8000width/80000period/firstdelta
1000120mu. No master eraseerror. Exact5event/ID parser+8tests PASS. Bothsessions
restored Kasli/clock and Genesys192.168.2.3 localTTL/DMA/debug/Ethernet PASS;
all4leases; no persistent/GenesysSi writes. Evidence kasli03-rejected-cleanup-
{idle,recovery}-hardware-2026-10-17. Host ConnectionResetError/uncleanwarning
remain upstream issue. Next isolated structured master recordstop reply overlay.


Structured master recordstop2026-10-17 build PASS: isolated optional
--dma-record-result adds shared boolean reply to mailboxproto/runtime/ksupport;
uploadNACK sendsfalse, kernel receives/ACKs before raising standardDMAError.
Success sends true; internalrecordstop faults not masked. New worktree preserves
old artifacts/reference. Runtime+ksupport built, generatedmemory/CSR/regions
byteidentical to qualifiedmaster; runtimebine65fec3e...1754560B. No HW access.
Evidence kasli03-dma-result-build-2026-10-17. Next guardednormalDDMA then
negative/recovery requiringDMAError and no abort/uncleanwarning.


Structured mastererror2026-10-17 physical PASS: newruntimee65fec3e... first
normalDDMA8edges; independent1054BuploadNACK yields actualDMAError with
Failed-to-upload message, notConnectionResetError. No sessionaborted/cleanup
error; next hostsession same-name validDDMA8edges and no unclean-kernel warning.
Both sessions restored Kasli/clock and Genesys192.168.2.3 localTTL/DMA/debug/
Ethernet PASS; all4leases; no persistent/GenesysSi writes.10parser/preflight
tests PASS. Evidence kasli03-structured-master-{positive,rejection}-hardware-
2026-10-17. Next same-kernel catch+validDDMA without core.reset/restart; actual
runtimefaultstatus/pausedRX hardware remain NOT_RUN.


Samekernel catch2026-10-17 physical PASS: oneinitialcore.reset,1054B NACK
caught asDMAError, break_realtime, samename valid170B/nativeplayback8edges/
8000width/80000period/firstdelta1000120mu. No reset/restart/reconnect between
negative/positive; exactAUX rejection+cleanup+success sequence PASS. Actual
NAC3compile and12parser/preflight tests PASS. Fullrestore Kasli/clock and
Genesys192.168.2.3 localTTL/DMA/debug/Ethernet PASS; all4leases, no persistent/
GenesysSi writes. Evidence kasli03-native-ddma-catch-hardware-2026-10-17.
Sourceaudit: context.__exit__ skips saved-now restoration when stop raises;
experiment uses break_realtime, not proof of cursorrestoration. Next optional
exception-safe cursorfinally fix; playbackfault/pausedRX hardware NOT_RUN.


Exception-safe cursor2026-10-17 physical PASS: isolated copied hostpackage
try/finally restores exactsavednow on uploadDMAError and success before any
break_realtime. Samekernel caught rejection thenvalidDDMA8edges/8000width/
80000period/firstdelta1000120mu PASS; nointerveningreset/restart. Hostmethod
negativecontrol/properduration/sameexception/unchangedoriginal/tamperchecks
and actualNAC3compile PASS;12parser tests PASS. Fullrestore Kasli/clock and
Genesys192.168.2.3 localTTL/DMA/debug/Ethernet PASS;all4leases; no persistent/
GenesysSi writes. Evidence kasli03-native-ddma-cursor-hardware-2026-10-17.
Sharedhostpackage untouched; explicithashed childoverlay only. Next consolidate
reproducible overlay/testselection, then distinctplaybackfault qualification.


Qualified entrypoint2026-10-17 offline PASS: checked-in21-file pinned profile,
relocatable artifactroot/repo, default fresh review+dryrun; explicitexecute
delegates existing all4-lock wrapper and requires finalsession+restorePASS.
Stale/missing/unpinned/digest/proof/unguarded references rejected.3unittests
including dryrunonly and false-success exit0/restoreFAIL PASS. Actual profile
validation+parentpreflight PASS, noHW. README/Make test-drtio-qualified-profile,
review-drtio-qualified,test-hw-drtio-qualified added. Evidence qualified-drtio-
profile-offline-2026-10-17. Newexecute entry NOT_RUN (underlyingparent/scenario
physicalPASS); next guardedqualification via newentry then playbackfault work.


Qualified Makeentry2026-10-17 physical WRAPPER_PASS:21fileprofile/hash/preflight
then exact guarded sessionPASS/restorationPASS; samekernel DMAError+cursor
restoration+8physicaledges PASS. Kasli/clock and Genesys192.168.2.3 normallocal
TTL/DMA/debug/Ethernet restoredPASS,all4leases; no persistent/GenesysSi writes.
README execute qualification updated. Evidence qualified-drtio-entry-hardware-
2026-10-17. Next native expired-playback admission rejection; master currently
propagates startNACK as sessionerror. Future resultreply must drainlocalDMA/
restoreCRI before raising; actualplaybackfault/pausedRX remainNOT_RUN.


Expired start2026-10-17 offline/build PASS: valid170B trace requested at8,
catchDMAError thenfutureplayback experiment actualNAC3compilePASS. Backend
ASan/UBSan now16000000/start8 rejectsbeforecopy/start, nofaultlatch, future
24000000 recovers. Optional master --dma-start-result repliesboolean; kernel
ACKs then drainslocalDMA/restoresCRI/handleslocalerrors before remoteNACK
raise; no waitforabsentstatus. New isolatedruntime+ksupport built; mapsidentical,
runtimebin4968da4a...1756244B. NoHW; candidatepositive/expiredphysical NOT_RUN.
Evidence kasli03-dma-start-result-build-2026-10-17. OldownCargocaches archived
and1207filehashes verified; finalimages preserved and pinnedprofilepreflight
stillPASS. Next candidatemasterpositive thenexpiredNACK/recovery qualification.


Expired admission2026-10-17 physical PASS: master4968da4a... firstnormalDDMA
8edges, secondsession onevalid170B upload, timestamp8 startNACK/caughtDMAError,
samekernel futureplayback8edges/8000width/80000period/firstdelta1000120mu.
No reupload/reset/restart between negative/positive; exact177ACK/181NACK/
181ACK/182status0/179ACK sameID PASS. No sessionabort/firmwarefault.14parser/
preflight testsPASS. Both sessions restored Kasli/clock and Genesys192.168.2.3
localTTL/DMA/debug/Ethernet PASS;all4leases; no persistent/GenesysSi writes.
Evidence kasli03-native-ddma-expired-hardware-2026-10-17. Admissionrefusal,
not activeplaybackfault; negativeenginecounter not independently sampled.
Next candidate upload/cursor regression then separate pinnedprofile version.


Start-result qualification2026-10-17 physical PASS: new master4968da4a...
regression catches upload DMAError, restores exact cursor on failure/success,
then same-kernel native playback8edges/8000width/80000period PASS. No reset
between error/recovery. Kasli/clock and Genesys192.168.2.3 localTTL/DMA/debug/
Ethernet restoredPASS under all4leases; no persistent/GenesysSi writes.
Evidence kasli03-start-result-cursor-hardware-2026-10-17. Separate23-file
start-result profile now default, previous21-file cursor profile preserved.
Normal/expired/cursor physical proofs bind exact runtime/Genesysimage hashes;
new rendered command equals physically executed cursor session exceptoutput/
wrapperpath; observer identical. Actual profile hashvalidation/preflight and
3runner testsPASS; no additional hardware session through newprofile entry.
Evidence start-result-profile-offline-2026-10-17. Next activeplayback fault-status
qualification; expired admission rejection is not activeplaybackfault proof.


Completion policy2026-10-17 offline PASS: ASan/UBSan service lifecycle for
raw0/4/8/12 -> AUX0/1/2/3, exact source/destination/ID/channel/64-bit timestamp,
no start/erase while status pending, no replay with faulted readiness, explicit
idle cleanup allowed after delivery. This tests dispatcher policy with mocked
backend/readiness, not physical completion faults or runtime polling. Existing
ddma_poll latches backendfaulted on native CRI errors; recovery requires outer
restoration, not same-kernel retry. Internal CSR faults terminate service.
NoHW accessed. Evidence ddma-completion-policy-offline-2026-10-17. Next: design
a separately hashed opt-in lab fault trigger and RTL proof before hardware;
assert accepted/active before injection, actual CSRerror and AUXstatus, master
exception, refusal of reuse, bounded restoration. Never report admissionNACK
or synthesized AUXstatus as active hardware-fault proof.


Active-read fault2026-10-17 RTL PASS: future trace admitted before timestamp,
AXI addresses accepted; readpayload held until liveTSC passes firstevent. Native
decoder/CRI/SED reports underflowraw4/channel0/timestamp9600; no forcedstatus,
no erroneousTTLedges, exactAXIdrain, subsequent freshRTLtracePASS. All8async
engine/admission testsPASS81.421s. Functionalreset/idealmemory simulation only;
no physicaltrigger/AUX/masterexception qualification. Evidence ddma-active-read-
fault-rtl-2026-10-17. SATELLITE_DMA documents bounded separatelyhashed hardware
trigger requirements. Normalprofile unchanged, noHW accessed. Next implement
and simulate opt-in bounded AXI delay trigger with response-stability/order
checks before candidateimage build; firmwarefault reuse remains prohibited.


Bounded read-delay2026-10-17 RTL PASS: opt-in standalone DMAReadDelay fixed
countdown, accepts only caller-idle/noRVALID; busy/retrigger rejected; exposed
RVALID never withdrawn.5unit tests include exact12beat data/ID/LAST/RESP order
and stability underbackpressure. Integrated1600cyclehold on actual asyncDMA/
CRI/SED causes nativeunderflow4/channel0/timestamp9600 after active/outstanding
reads, exactdrain/noerroneousTTL/freshRTLplaybackPASS. Full9engine testsPASS
101.488s. Evidence ddma-bounded-read-delay-rtl-2026-10-17. NoHW accessed, normal
image/profileunchanged. Not a physicalfault qualification; nohardwareinstantiation
orCSRcontrol yet. Next offline integrate opt-in control/telemetry and validate
physicalclock-derived delay (>1mslead, belowwatchdog) beforecandidatebuild.


Delay control2026-10-17 offline PASS: separate LabDelayedDMACSR appendsone-shot
arm/status/counters, preservesoriginalDMAaddresses. Busy/duplicatearm rejected;
acceptedlaunchconsumesarm evenif RVALID/watchdog prevents injection. Watchdog
mustexceed2xhold;fixedclockderiveddelay>1ms,<=1048576cycles.3controltestsPASS
includingRVALIDrefusal/watchdogboundary/noautomaticrepeat;5gate regressionsPASS.
Standalone RTL/map generated explicitexample100MHz/2ms=200000cycles; notmeasured
boardclock/notVivadosynthesis/notGenesysimage. Evidence ddma-delay-control-offline-
2026-10-17. NoHW accessed. Next fullPSCSR/nativeSED faultintegration simulation,
then reviewtargetclock/optinimagewiring; dedicatedexperimentlead mustbe<hold
(existing50mspositivelead willnotfault with2mshold).


Full delayCSR/SED2026-10-17 RTL PASS70.669s: modeledPSAXI writes arm/config/
start; futuretimestamp beforelaunch, activeDMA/acceptedreads duringhold; native
underflow4/channel0/exacttimestamp readthroughCSR, exactdrain/noerroneousTTL.
Pendingresult blocksrestart andretainssnapshot; explicitclear/unarmedfreshtrace
produces2exactTTLedges,triggercount remains1. Evidence ddma-delay-csr-sed-rtl-
2026-10-17. Functionalreset/scaled800kHzmetadata/1600cyclehold only; noHW/firmware/
AUX/masterexception. CSRreuse isnot firmwarefaultrecovery. Initialtest harness
lackedAuxPS clockdomains; corrected to existingCSRfixtureclocks before PASS.
Next offline targetclock/optinGenesyswiring and map/firmwareguard review before
candidatebuild; currentqualifiedimage untouched.


Genesys delaytarget2026-10-17 HDL/map PASS: explicit opt-in flags require
satelliteDMA; defaultDMACSR path retained. ImportedPS PL0 XCIconfigured125MHz
matchedexactly, SHAprovenance inmap; 2ms=250000cycles. Missing/ambiguous/mismatch
clock rejected;4controltestsPASS. ActualGenesysHDL/XDC/map generated fromexisting
PS/PHY exports, alloriginalDMAregisteraddresses unchanged. Evidence genesys-delay-
target-hdl-2026-10-17. NoVivadosynthesis/route/bitstream orHWaccess; physicalclock
measurement/firmwarearm/wrapperqualification pending. Next offline armprotocol/
mapguards and boundedfault-experiment integration before candidateimage build.


Labarm2026-10-17 offline PASS: opt-inbuilder validateschecked125MHz/2ms map,
generatesseparateCoverlay; normalfirmware.c/ddma_runtime.h byteunchanged. UART F
requirescompletetrace/idleready/noerror, oneeligibleattemptperboot; helperwrites
onlyARM aftercyclecount/counter/statechecks andrequiresARMEDreadback. ASan/UBSan
refusal/exactwritePASS;3Pythonmap/source/normalwrapperrefusaltestsPASS. Actual
overlayA53objectcrosscompilePASS (-Werror withspecificoldunusedfunction waiver);
fullRust/linkELF NOT_RUN. Normal23fileprofilepreflightPASS. Evidence ddma-lab-arm-
offline-2026-10-17. NoHWaccess. Normalnativewrapperrejectslabfirmware. Next full
labfirmwarebuild and dedicated boundedfaultsession telemetry/exceptionevidence
validator beforehardware; noindependentUARTclient orfaultlatchbypass.


Labtelemetryfirmware2026-10-17 fullRust+C/link PASS: separateUARTarmoverlay
ELFmetadata pinslabheaders/buildoverlay andchecked250000cyclemap. LAB_ACTIVE
requiresactualactive/holding/trigger1; LAB_COMPLETE reportsrawerror/channel/64bit
timestamp/accepted/completed/backendfault, bothonce.2actualCheaderASan/UBSan
suites+3PythonguardtestsPASS. Evidence ddma-lab-telemetry-build-2026-10-17. NoHW
access/loading; sampledmarkers arenot AXIdrain/TTLsilence proof. Normalfirmware
sources unchanged. Next dedicated faultsession evidencevalidator/experiment and
wrapperintegration (independentdrain/TTLmetrics) beforecandidateFPGA build/use.


Activefaultparser2026-10-17 offline PASS: syntheticfixtures requirearm/admission/
active/status/completion order, raw4->AUX1, exactID/timestamp/conservation/faultlatch,
caughtkernelmarker andindependentTTL/AXIdrainsnapshot inputs.2tests withnegative
controlsPASS (includingNACK,wrongstatus,duplicate/reorder,TTLactivity,undrainedAXI).
Not ahardwarerunner/countercollector; parentrestoration separatelyrequired.
Evidence ddma-active-fault-parser-offline-2026-10-17. NoHW accessed. Dedicated
experiment andcountercollection/wrapperintegration stillpending; next implement
boundedhost-arm handshake andcompileexperiment before enablinghardware path.


Activefaultexperiment2026-10-17 NAC3compile PASS: uploads2TTLrecords, bounded
hostRPC handshake afterupload,8mualigned currentcounter+1.5ms playback,catches
onlyRTIOUnderflow/reportsstarttimestamp; noretry/erase/reset. Helperusesfresh
request/token/exactack,10stimeout, noHWaccess.4synthetichandshake/parsertestsPASS;
parser nowtieskernel timestamp toactualcompletion. Evidence ddma-active-fault-
experiment-offline-2026-10-17. Dedicatedparenthandshake/independentcountercapture
notimplementedyet; noHWexecution. Candidatelead mayfail1msadmission due latency,
whichmustfailqualification. Next integrate boundedparentcollection usingexisting
leases/restoration; normalwrapper remainslab-refusing.


Independentmetrics review2026-10-19: completedRTLrun PASS84.386s. Newseparate
LabDMAMetrics countsactualAR/RLASThandshakes andbothTTLedges inRTIOdomain with
registeredGrayCDC tosys. UnitPASS andfullPSCSR/SEDtest reads countersmatching
independentsimulationmonitors: failedtrace0edges, unarmedpositive2edges, AXI
request/completionconserved. Evidence ddma-independent-metrics-rtl-2026-10-19.
NoHWaccess; notwiredintoboardtarget, additionalGrayphysicalconstraints and
guardedcollection pending. This isRTLproof only, not physical activefaultPASS.


Kasliremovalcheckpoint2026-10-19 physical PASS: threeguardedsessions identity
DNA0048458a64b04854, existingSFP/JBloopback. Normalmanagement/counter/reset/TSC/
DIO+samekernelDMAerror/cursor/recovery8edgesPASS. Stability4096edges/2048pulses
PASS;twoforcedGTHreset DOWN/reinit/TSCACK/UP+DIO cyclesPASS. LongfragmentedDDMA
3versions/9plays/522exactedgesPASS. Every session restoredKasliSRAMdiagnostic/
reviewedvolatileclock andGenesys192.168.2.3 localTTL/DMA/analyzer/MonInj/Ethernet
PASS. Flash/OTP untouched; all4leases verifiedavailable/released. Kaslireadyfor
removal. Evidence kasli-final-{regression,stability,long-dma}-2026-10-19; English
handoff diagnostics/drtio/KASLI_HANDOFF_2026-10-19.md. Recoverypackage under
releases/kasli-handoff-2026-10-19; prepared-hostsnapshot, toolchains separate.
Activeplaybackfault hardware remainsNOT_RUN; noexperimentalimage loaded.


Resume2026-10-20 offline: optin delayedGenesystarget nowcontainsindependent
AR/RLAST/TTLmetrics; originalCSRaddresses preserved, mapindependent_metrics=true.
TTLGraycrossing exactly32bits addedto8ns maxdelay/skewtimedgroup set; routed
checker requires9groups/202endpoints forlabvariant, normal8/170unchanged.
ActualHDL/map/constraints generatedPASS and4unit/negativecontrolsPASS. First
extractionattempt rejectedMigencompressedname; exactgeneratedname nowchecked.
Evidence genesys-delay-metrics-hdl-2026-10-20. NoHWaccess/leasesneeded; Kasli
removalcheckpoint preserved. Synth/route/physicaltiming andfirmwarecounter
collection stillpending. Next offline candidatebuild/metriccollection integration;
physicalexternaltests require confirmed available Kasli andallboardleases.


Metricsfirmware2026-10-20 fullRust+C/link PASS onactualmetricsmap. Strictbuilder
requiresindependent32bitCSRfields; actualcounterbaseline/finalreads logged, no
counterwrites. Parserconsumes orderedbounded32bit snapshots withmoduloAR/RLAST
deltas andTTLsilence; epoch/settling/restoration stillparentrequirements.
2ASan/UBSan suites+6Pythonbuild/parsertestsPASS; normalprofilepreflightPASS.
Evidence ddma-independent-metrics-firmware-2026-10-20. NoHWaccess. Separate
Vivadocandidatebuild STARTED (exec75189, build-vivado/genesys-delay-metrics-route-
2026-10-20); noimplementationPASS claimed yet. Next auditbuild and9group/202
endpointtiming results, resolvefailuresoffline, then dedicatedwrapper integration.


Delaymetricsimplementation2026-10-20 PASS: Vivadosynth/route/bitgen completed,
timing and17skewconstraintsmet. RoutedCDC9groups/202endpointsPASS,8nsrequirement
minslack7.264ns. Bit81551ca1...,map024e485e...matchesmetricsfirmware. Initial
finalvalidator failedold8/170count; correctedlabcount, sameartifacts recheckPASS
withoutrebuild/constraintrelaxation.2syntheticvalidator testscovernormal/lab,
missinggroup/stalehash/endpoints/skew andstalePASSremoval. Evidence genesys-delay-
metrics-implementation-2026-10-20. NoHWaccess/programming. Next dedicatedparent
handshake/metriccollection/epoch/settling/restoration integration before physical
use; Kasliavailability mustbeconfirmed withsharedlocks if/when needed.


Labfaultchild2026-10-20 offlinePASS: boundedsubprocess/handshake pumpusesexisting
UARTobject/parentleaseFD, opensnoHW; validatesrequestbeforesingleF, verifiesone
successreplybeforeatomicACK. Failureterminates/reapschild; finiteUARTtimeout
required. Atomicrequestpublication eliminatespartialJSONrace.5syntheticprocess/
UART/handshaketestsPASS. Evidence lab-fault-process-offline-2026-10-20. NoHW
access. HelpernotwiredintoExternalSessionyet; normalwrapperstilllab-refusing.
Next strictartifact/overlay/mapadmission andguardedparentintegration with
metric/epoch/settling/evidence/restoration checks beforephysicaltest.


Labfaultadmission2026-10-20 offlinePASS onactualcandidateartifacts: explicit
standaloneidle/active+ack, currentgeneratedC/helpers, ELF/map/bitstream/routedCDC
hashes9groups/202endpoints verified. Active requires exactprior idlecounter/DIO/
snapshot/restorationproof; empty/oldproof refused.2preparedhosttestsPASS including
stalehelper/overlay/conflictingmode negatives. Evidence lab-fault-admission-offline-
2026-10-20. NoHWaccess. HelpernotwiredintoExternalSessionyet; normalwrapper
remainslab-refusing. Next implementliveidlecounter/epochprobe andguardedbranch,
thenofflineintegrationtests. Activephysicalmode blockedwithoutnewidleproof.


Labidleparent2026-10-20 offlinePASS: read-onlyI returnsready/TSCepoch/pristine
DMA-arm-error/independentcounters, twosamplessameepoch/stableedgesrequired.
ActualguardedExternalSession explicitidlebranch validatesoverlay/artifacts,
probesexistingUARTafterDIO; onlylivesuccesssets lab_idle_countersPASS, outer
restorestillrequired. Activeparentmode explicitlyrefused. Fullidlefirmware
Rust+C/linkPASS,2Csanitizers+5Pythonprobe/admission/parentcontroltestsPASS;
actualparentdryrun andnormalprofilepreflightPASS. Evidence lab-idle-parent-offline-
2026-10-20. NoHWaccess, physicalidleproofNOT_RUN. Next offlineactiveparent
integration withexactidleproof/epoch/settling/restorationguards; anyphysical
window requiresconfirmedKasliavailability andallsharedleases.


Labactiveparent2026-10-20 offlineintegrationPASS: explicitactivebranch admitted
onlywithexactprioridleproof/currentoverlay/artifacts. Existingparentleases/UART
spanpreidle, boundedexperimentarm, postfaultsettledsamples; epochunchanged/TTL
silent, pendingraw4/faultlatch1/trigger1,1accepted/1completed,nonzeroAXIdrain
required. Telemetrytimestamp/counters crosschecked; normalDMAprobeexcluded, no
retry/reset/erase. Parentrestorestatus neveroverwritten.16testsPASS andnormal
profilepreflightPASS. Evidence lab-active-parent-offline-2026-10-20. NoHWaccess.
Physicalactivepreflightblockedwithoutnewidlecounterproof. Next confirmavailable
boardsunderexistingall4locks andrunboundedlabidle qualification ifavailable;
otherwise continueofflinepreflight/configreview. Publishednormalcheckpoint intact.


ARTIQboardallocation2026-10-20: userconnectedKasli1, confirmedreadonlyJTAG
DNA007865085f704854/topology1-1.2/USB001:007 undernamedKASLI01lease. Other
Kaslis03/04 assignedsecure-link, notaccessed. ExistingdiagnosticSi5324snapshot
PASS:28registerstwice,nostabilitychanges,0NACKretries,PLLlocked;80sbounded
session restoredmux/busPASS and releasedlease. NoSRAM/flash/clockprofilewrites.
Capturetool explicit--boardKASLI01 supports snapshotonly; default03 unchanged,
newboardrestore refusedbeforeHW;2selector testsPASS. Evidence kasli01-identification-
clock-2026-10-20. Next prepareandqualify01-specificclockrestore plusdistinct
masterMAC/netboot/runtimeconfiguration; old03profiles mustnotbe reused blindly.
Labactivehardware remainsNOT_RUN; normalGenesys/removalcheckpointunchanged.


KASLI01clockrestore2026-10-20 physicalPASS: explicitboard/DNA/snapshothash/driver/
complete23registerplan binding added; existing03planbinding remainsPASS. Fresh
28registerdoublebaseline, diagnosticEEM/GTPoff/SFPdisable7 checked; volatile
Si5324softreset/profile/ICAL/readback/PLL/frequencyPASS, mux/busrestorePASS.
152.035s under01lease only; nootherboard,FPGA,flash/OTPwrite.5clockselector/
restoretestsPASS. Evidence kasli01-clock-restore-2026-10-20. Frequencyapprox
125.50MHz againsthost meets existing1percentcriterion, notprecision/jitterproof.
Next isolatedmaster01build withuniquevolatileMAC; old03images not reused.


Master01source2026-10-20 prepared: isolated486e8f897 source with existingRAM-only/
NAC3DMA/resultreply overlays plus explicitMAC02:4b:01:48:48:54 in sharednetwork
settings (bootloader+runtime). LLfe80::4b:1ff:fe48:4854, DHCP.2MACshape/type
testsPASS; historicaldefault03 unchanged. Evidence kasli01-master-source-2026-
10-20. CPUbuildSTARTED exec66017 inbuild/kasli01-dma-start-result-2026-10-20;
Nix fetchingRustnightly2021-09-01, finalbuildNOT_YET_QUALIFIED. FPGA mustalso
be rebuilt fornewbootROMMAC, not old03bit. NoFPGA/flashload. Next auditbuild,
resolve dependency errors andprepare01-specific guardedruntime wrapper.


KASLI01 master CPU checkpoint (2026-10-20): full bootloader/runtime/ksupport
build PASS using the pinned toolchain. Bootloader 112288 bytes fits 131072-byte
ROM at reset address zero; mem.init matches bootloader, generated memory/CSR
maps match the previous qualified master. New per-board MAC is embedded in
shared bootloader/runtime settings. Vivado synthesis PASS (zero critical
warnings/errors), implementation still running; complete FPGA qualification
and physical KASLI01 netboot/runtime/DRTIO remain NOT_RUN. No hardware access
in this checkpoint. Board-specific guarded wrapper adds KASLI01 identity and
only KASLI01+Genesys runtime leases, explicit UART/USB selection, exact clock
validation/profile binding and restoration-backup preflight. All 13 Kasli
offline tests and historical profile preflight PASS. Evidence:
`evidence/kasli01-master-cpu-2026-10-20`. Next qualify FPGA timing/ROM/artifacts
and execute bounded KASLI01 netboot with diagnostic/clock restoration before
attempting the external DRTIO lab-idle qualification. KASLI03/04 untouched.


KASLI01 FPGA/netboot checkpoint (2026-10-20): Vivado implementation and
bitstream qualification PASS, setup/hold/pulse slack 0.092/0.051/0.264 ns,
zero failing summary endpoints. Physical DNA matched under named01 lease;
SRAM netboot CRC/SDRAM/inherited memory test PASS. IPv6 TCP negative controls
and listener recovery PASS, own MAC confirmed. Runtime RAM download 1756420
bytes acknowledged PASS; runtime execution and memory readback NOT_RUN.
Diagnostic restoration/register checks PASS, lease released. No flash/OTP/Si
profile writes; Genesys and Kasli03/04 untouched. Evidence:
`evidence/kasli01-master-fpga-2026-10-20`,
`evidence/kasli01-netboot-download-2026-10-20`. Next guarded KASLI01 runtime
execution/management with qualified clock restoration, then external DRTIO.


KASLI01 runtime checkpoint (2026-10-20): physical RAM runtime startup PASS
after expected clock-switch reboot/two netboot loads. Standard coremgmt log
two independent connections PASS; two standard artiq_run counter/RPC kernels
PASS (1124648/1124712 mu advances), no TTL writes. Diagnostic restoration and
volatile Si5324 exact profile/readback/PLL/coarse-frequency restoration PASS.
Wrapper held sorted KASLI01+Genesys leases through restoration and released
both; Genesys not accessed, Kasli03/04 untouched, no flash/OTP writes. Evidence
`evidence/kasli01-runtime-management-2026-10-20`. External KASLI01 DRTIO/DIO/DMA
remain NOT_RUN; next adapt the external test configuration for this board,
qualify link/TSC/reset/DIO before lab-idle/active-delay experiments.


KASLI01 external DRTIO attempt (2026-10-20): FAIL at satellite AUX startup,
before cold-release/TSC/DIO. Master runtime/management/counter/RPC repeat PASS.
Firmware's generic failure does not distinguish magic/reset/RX-up admission;
physical cable fault is not established. No bypass, no remote DIO/DMA claim.
KASLI01 diagnostic+volatile clock restore PASS; Genesys normal runtime/debug/
Ethernet restore PASS at192.168.2.3; both shared leases released. No flash/OTP/
SD/GenesysSi writes or Kasli03/04 access. Old hw_server absent; Genesys-filtered
server restarted under lease at172.17.0.3:3121, container a4f3adefe2bd. Evidence
`evidence/kasli01-external-idle-2026-10-20`. Next offline: distinguish startup
admission failures with exact read-only register telemetry before retrying.
External link/TSC/reset/DIO and lab-delay hardware qualification remain pending.


AUX startup diagnostics (2026-10-20): external exception path now captures
seven sequential read-only DAP status/control values under the existing parent
Genesys lease before restoration; exact cable/PSU selection required. Original
exception preserved, telemetry failures cannot skip outer restoration. Two
offline tests PASS; actual-map Tcl generation and KASLI01 external preflight
PASS. Hardware capture NOT_RUN. Evidence `evidence/kasli01-startup-status-
offline-2026-10-20`. Next one bounded retry to distinguish PL/reset/RX state;
no gateware/firmware admission bypass, no new hardware access this checkpoint.


KASLI01 external retry with status (2026-10-20): AUX startup FAIL again;
post-failure read-only DAP shows correct0x44525430 magic, monitor_reset0,
aux_in_reset0, aux_rx_up0. RX link admission absent; exact failing poll and
cable/module fault not proved. monitor_status0 is unrefreshed snapshot, not
live PHY diagnosis. Master runtime/management/counter repeat PASS. Both-board
restoration PASS (Genesys192.168.2.3), leases released, no flash/OTP/SD/GenesysSi
writes, Kasli03/04 untouched. Evidence `evidence/kasli01-external-status-2026-10-20`.
Next requires physical confirmation of KASLI01 SFP1-to-Genesys SFP path/modules;
no identical retry or RX-up bypass until checked. External TSC/DIO/DMA pending.


KASLI04 preparation (2026-10-21): user selects04/SFP1 for Genesys. Read-only
JTAG under04 lease confirmsDNA006c440674704854 USB1-11.1/001:036; no FPGA/
reset/UART/I2C/clock/flash access, mode10 unchanged. Isolated pinned master
source prepared with MAC02:4b:04:70:48:54; CPU build started, unqualified.
Evidence `evidence/kasli04-preparation-2026-10-21`. Known04mux70 NACK from
secure-link remains unresolved; runtime blocked until board-specific clock
snapshot/restoration and retained baseline are qualified. Do not reuse01/03
clock data or overwrite04 mode10 with generic restoration. Next offline CPU
qualification; Kasli01/03 untouched.


KASLI04 EEM correction (2026-10-21): user confirms repaired electrical fault;
only EEMmux physically removed. Historical0x70NACK is expected absence. Pinned
Si5324 init unnecessarily selects0x70 before clockmux0x71; explicit opt-in
preparation overlay omits only that statement, preserves0x71/Si identity/ACK
checks. Oneoffline testPASS; isolated correctedCPU build launched, pending
qualification. NoHWaccess thischeckpoint: FTDI helper import stopped on missing
pyftdi before any access. Next fixed04-only snapshot via0x71 with routing
restore, then clock/retained-SRAM restoration qualification. Evidence
`evidence/kasli04-no-eem-mux-2026-10-21`. Prior absent-mux blocker superseded
by user correction; no missing-device waiver for0x71/Si5324.


KASLI04 current clock/CPU checkpoint (2026-10-21): freshDNA/idle mode10
verified under04lease, FTDI B clock readPASS via0x71 only.28registers twice
exact, SiID0182/PLLlocked; mux71 restored/readback0, FTDI+lease released. No
absent0x70 access/Si configuration/FPGA/reset/flash/otherboard actions.
Corrected no-EEMmux CPU build+embedded ROMPASS,112296B in131072B/reset0;
Vivado buildSTARTED exec47085. Evidence `evidence/kasli04-clock-cpu-2026-10-21`.
Next FPGAqualification and04-specific volatile clock+retained-mode10 restore
qualification before runtime. Current clock access is working; historical
removed-EEMmux NACK is not a blocker.


KASLI04 clock plan (2026-10-21): existing planner and baseline binding extended
to exact04DNA/snapshot; complete23-register replay, status/command excluded,
onlymux71, runtimeleases Genesys+04. Sixoffline clocktestsPASS, including04
actualbaseline/wrongboard/changedprofile controls. Plan remainsOFFLINE ONLY,
not physically exercised. Capture/runtime wrappers still refuse04 pending
exact retained-mode10 and volatileclock restoration wrapper. Vivado synthesis
ongoing exec47085; noHWaccess thischeckpoint. Evidence
`evidence/kasli04-clock-plan-2026-10-21`. Next bounded04restoration qualification
and completeFPGA checks before netboot/runtime/DRTIO.


KASLI04 clock/SRAM restore hardware (2026-10-21): PASS85.061s under04lease,
exactDNA/idle-mode10/hash-pinned images; temporary full-checker outputsoff,
fresh28registerdoublebaseline exact beforeSiwrites. Existingboundedsoftreset/
23registerprofile/ICAL/readback/ID/PLL/coarsefrequencyPASS,0retries,26.604s.
Onlymux71 addressed; mux70 absent, neveraccessed. Routing/bus restoredPASS,
mode10reloaded/UARTversion+mode+idlePASS; countersrestart, no oldone-shot replay.
Lease released. NoFlash/OTP/SD/Genesys/otherKasli access. Evidence
`evidence/kasli04-clock-restore-2026-10-21`; reproducer
`scripts/test_kasli04_clock_restore_hw.py` defaultoffline. Vivadoimplementation
stillrunning. Next qualifyFPGA and integrate04-specific restore into netboot
wrapper before masterruntime/DRTIO.


KASLI04 parent integration (2026-10-21, offline): guarded netboot wrapper
now selects04DNA/MAC/LL with only04+Genesys leases, explicit USB/UART; checks
retained idlemode10 before programming. Runtime preflight binds physical
clockexercise freshregisters to04baseline and requires restorePASS, mux71-only
plan. Runtime cleanup uses existing checked diagnostic/clock exercise, restores
original04mux71routing withreadback, then reprograms hash-pinned retainedmode10
and checks version/mode/idle. Errors preserveFAIL while outerGenesysrestore
stillruns. Old01/03 selections unchanged.15Kaslioffline testsPASS, py_compile/
diffcheckPASS; full04preflight/HW NOT_RUN awaitingFPGA. Vivadorouting ongoing.
Next qualifycompleteFPGA and run04netboot/runtime with restoredmode10, then
externalDRTIO. NoHWaccess thischeckpoint.


KASLI04 physical boot (2026-10-21): completeFPGAqualificationPASS, slack
0.092/0.051/0.264ns. GuardedexactDNA/mode10precheck/SRAMboot/CRC/SDRAMtest
PASS. IPv6netbootTCP timedout beforepayload; runtime/management/DRTIONOT_RUN.
Diagnostic+retainedmode10restorePASS; clocksunchanged,04+Genesysleasesreleased,
Genesys/01/03untouched,noFlash/OTP/SDwrites. Evidence
`evidence/kasli04-boot-network-2026-10-21`. Next physical network check:04SFP0
to host/switch;04SFP1 remainsDRTIOtoGenesys. No identicalretry until checked.


KASLI04 network recheck (2026-10-21): userconfirms switchlink. Physicalboot
PASSagain; netbootTCP timeout beforepayload, runtimeNOT_RUN. Hostcache
duringleasedsession showed ownIPv6LL/MAC REACHABLE; not a proved disconnected
cable. Mode10restorationPASS, clocksunchanged, bothleasesreleased, noGenesys/
otherboard/Flashaccess. Evidence `evidence/kasli04-network-recheck-2026-10-21`.
Added next-trial TCPstage/errorneighbor capture before restoration;15offline
tests+compilePASS. Next bounded instrumented network-only trial; no hardware
request needed yet, no identical blind reload.


KASLI04 instrumented TCP trials (2026-10-21): network-only trialPASS, three
TCPnegative/recovery connections and1756088B RAMdownload acknowledged;
bootcommandNOTsent/runtimeNOT_RUN. Subsequentruntime-intendedtrialFAIL at
firstTCPconnect (`negative-0:connect`), beforecommands/payload; ownIPv6neighbor
DELAYaterror. Bothmode10restorationsPASS,leasesreleased,clockprofileunchanged,
noGenesys/otherKasli/Flashaccess. Evidence
`evidence/kasli04-netboot-stage-2026-10-21`. IntermittentpostprogrammingTCP
readiness established, causeunknown. Next boundedtime-to-first-connect probe;
switch/linkstartup delay onlyhypothesis, no switchconfigurationchanges.


KASLI04 boundedreadiness (2026-10-21): firstTCPconnect after~5s in two
trials. Emptyprobeclose/immediatereconnect refused; retainedconnection fixed
that sequence. Secondtrial passedcommands+RAMdownload and firstruntimeboot
reached Si5324clocksetup/expectedreboot tobootloader; secondTCPdownloadconnect
timedout. Runtimefullstartup/management/RPCNOT_RUN. Bothmode10restoresPASS;
secondclock/profile/PLL/frequencyrestorePASS; leasesreleased,noGenesys/other
Kasli/Flashwrites. Evidence `evidence/kasli04-readiness-2026-10-21`.
Added opt-in<=45s/15attempts connect-only readiness retainingactualsocket;
2new+15existingtestsPASS. Extended same readiness to postclock-reboot second
upload (HW NOT_RUN), preservespanic/2bootlimits. Next onebounded extended
runtime test; no switchchanges/rootcauseclaim.


KASLI04 full runtime hardware (2026-10-21): PASS after boundedretainedTCP
readiness at initialboot and postclock-switch reboot. Bothuploads/bootcommands
complete; runtime/servicesPASS,2standardcoremgmtlogsPASS,2standardartiq_run
counter/RPCkernelsPASS (noTTLwrites). Temporarydiagnostic+clockexactprofile/
readback/PLL/coarsefrequency+originalmux71route+retainedmode10restorePASS,
clockrestore27.508s. Both04/Genesysleasesreleased,Genesysnotaccessed, no01/03/
Flash/OTP/SDwrites. Evidence `evidence/kasli04-runtime-hardware-2026-10-21`.
No externalDRTIO/TSC/DIO/DMAclaim yet. Next external04SFP1toGenesys idle
link/TSC/reset/DIOqualification with existingtwo-boardrestoration.


KASLI04 externalDRTIO/DIO (2026-10-21): physicalPASS KASLI04SFP1→Genesys.
AUXecho/masterlinkinit/TSCloadACK+4monotonicsnapshotsPASS,2nativecore.reset
kernels/resetACKPASS,2standardDIOkernels×8pulses remoteJB1→jumperedJB2 PASS
spacing100000mu,8nsphysicalresolution. FirmwareRX/senderrors0. Directleaf
destination1 laboratorysatellite only; phase/jitter/deterministiclatencyNOT
MEASURED,DMAnotplayed. BothboardrestorationPASS (04clock+route+mode10,
GenesysnormalCoreDMA/debug/Ethernet192.168.2.3),sortedleasesreleased. No01/03/
Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-external-idle-2026-10-21`. Next exact-proof nativeDDMA
playback and thenstability/recovery; labactivefault remainsseparatelygated.


KASLI04 nativeDDMA (2026-10-21): physicalPASS viaexternalDRTIO; exactidle
proof/PL/firmware admission checked. NativeAUXupload/play/status/erase IDs
matched, completionerror0,physical8edges width8000mu period80000mu firstdelta
1000120mu. Localruntime/management/counter andexternalTSC/reset/DIOrepeatPASS.
BothboardrestorePASS (04clock/route/mode10,GenesysnormalCoreDMA/debug/Ethernet
192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-native-ddma-2026-10-21`. ScopeonebasicnativeDMAplayback;
fragmentation/lifecycle/fault/phaseproofpending. Next boundedlifecycle or
fragmentation and linkstability/recovery, labactivefault separatelygated.


KASLI04 nativeDMAlifecycle (2026-10-21): physicalPASS,3uploads/versions,9plays
(6viahandle),replacement+erase/reupload;72physicaledges with threeexpected
width/periodsets. NativeAUXsequence/traceIDs/completionchecksPASS,no newfaults.
TSC/reset/DIOrepeatPASS. BothboardrestorationPASS (04clock/route/mode10,
GenesysnormalCoreDMA/debug/Ethernet192.168.2.3),leasesreleased,no01/03/Flash/
OTP/SD/GenesysSiwrites. Evidence `evidence/kasli04-ddma-lifecycle-2026-10-21`.
Nextmultifragmentupload thenstability/linkrecovery; no sustainedthroughput/
phaseproof.


KASLI04 fragmentednativeDMA (2026-10-21): physicalPASS, twoAUXuploadfragments
1010/10bytes/sametraceID thenplay/status/erasePASS.58physicalTTLedges width
8000mu period16000mu firstdelta1000120mu, no newservice/masterfaults.
TSC/reset/DIOrepeatPASS. BothrestoresPASS (04clock/route/mode10;Genesysnormal
CoreDMA/debug/Ethernet192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSi
writes. Evidence `evidence/kasli04-ddma-fragment-2026-10-21`. Scopeone
twofragmenttrace, notmaxcapacity/throughput. Nextstability/forcedlinkrecovery.


KASLI04 stability/recovery (2026-10-21): physicalPASS4096edges/2048pulses
256batches,4width/periodsets,256emptyreads,8nativeRTIOresets.2forcedGenesys
GTHresetcycles eachDOWN→reinit/TSCACK→UP→physicalDIOPASS. No newchecked
master/satellitefaults. Notphase/jitter/deterministiclatency orcontinuousBER
proof. BothrestoresPASS (04clock/route/mode10;GenesysnormalCoreDMA/debug/
Ethernet192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites.
Evidence `evidence/kasli04-link-stability-2026-10-21`. Nextconsolidatereproducer
profile andremainingboundedDMAqualification; labactivefault separatelygated.


KASLI04 consolidatedprofile (2026-10-21,offline): newexplicit schema2basic
nativeDMAprofile with30pinnedartifacts and5physicalPASSproofs. Exact04identity/
retained+bothboardrestoration required; expandedscenarios rejected. Historical
schema1catch/cursorrequirements anddefault03profileunchanged.4runner tests
PASS, realmake review-drtio-qualifiedPASSwithoutHW. Evidence
`evidence/kasli04-profile-offline-2026-10-21`; instructions
`diagnostics/drtio/KASLI04.md`, READMEcurrentboardallocationupdated.
NewentrypointphysicalexecutionNOT_RUN; priorindividualscenariosqualified.
Next executeconsolidatedprofile once, thenlongfragmentedDMA lifecycle and
separatelyadmittedfaulttests. NoHWaccess/boardstatechanges thischeckpoint.


KASLI04 consolidatedentryhardware (2026-10-21): make test-hw-drtio-qualified
with explicit04profilePASS/WRAPPER_PASS.30artifacthashes+5physicalproofs
verified,standardruntime/management/counter+externalTSC/reset/DIO+nativeDMA
8physicaledgesPASS. BothboardrestorationPASS,sharedleasesreleased,no01/03/
Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-profile-hardware-2026-10-21`; documentedentrypoint now
physicallyvalidated. NextlongfragmentedDMA lifecycle;faultlabseparatelygated.


KASLI04 longfragmentedDMAlifecycle (2026-10-21): physicalPASS,3twofragment
uploads1010/10B,9plays(6viahandle),replacement+erase/reupload,522physical
edges/allwidths/periodsPASS. Nativeoperationsequence/traceIDs/error0completion
checked, no newfaults;TSC/reset/DIOrepeatPASS. BothrestoresPASS (04clock/route/
mode10;GenesysnormalCoreDMA/debug/Ethernet192.168.2.3),leasesreleased,no01/03/
Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-ddma-long-lifecycle-2026-10-21`. NextnativeDMAerrorreporting/
recoveryon04;active-delaylabrequiresseparateidle-counterproof.


KASLI04 expiredDMAstart (2026-10-21): physicalPASS; valid170Btraceuploaded,
starttimestamp8 NACK/caughtDMAError; samekernel futureplaybackwithoutreset/
reuploadPASS8physicaledges, thenstatus0/eraseACK. ExactAUXsequence/IDchecked,
no newkernel/session/servicefaults. Admissionrejectiononly,notactiveunderflow.
BothrestoresPASS (04clock/route/mode10;GenesyslocalCoreDMA/debug/Ethernet
192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-ddma-expired-2026-10-21`. Nextsamekerneluploadrejection/
cleanup/recovery;activefaultrequiresseparateidle-counterproof.


KASLI04 rejecteduploadcatch (2026-10-21): physicalPASS,malformedfragmented
uploadNACK beforeplayback,caughtDMAError,cleanupACK then same-namevalid170B
record/play in samekernelwithoutreset/restart.8physicaledgesPASS;exactAUX
lengths/IDs/sequence/cleanupvalidated,no newfaults. BothrestoresPASS,04clock/
route/mode10,GenesyslocalCoreDMA/debug/Ethernet192.168.2.3;leasesreleased,
no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-ddma-catch-2026-10-21`. Nexttimelinecursor success/exception
restoration usingexistingisolatedhostoverlay;activefaultlabstillgated.


KASLI04 DMAcursor (2026-10-21): physicalPASS usingexistingisolatedhashchecked
hostoverlay. Exact savednow restored aftersuccess andexception before
resynchronization, samekernelrecovery8physicaledgesPASS;cleanup/AUXsequence
checked,no newfaults. Defaulthostinstallationunchanged. BothrestoresPASS
(04clock/route/mode10,GenesyslocalCoreDMA/debug/Ethernet192.168.2.3),leases
released,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-ddma-cursor-2026-10-21`. Nextlabidleindependentcounter
qualification beforeactiveunderflow injection; normalidleproofinsufficient.


KASLI04 labidlecounterqualification (2026-10-21): physicalPASS usingseparate
delay/metricsPL+labfirmware. TSC/reset/DIOPASS;2readonlyUARTsamplesready1/
epoch1,active/pending/armed/holding/fault/raw0,accepted/completed/trigger/
rejected0,AR/RLAST0,edges32stable. Noarmcommand/playback. BothrestoresPASS
(04clock/route/mode10;GenesyslocalCoreDMA/debug/Ethernet192.168.2.3),leases
released,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-lab-idle-2026-10-21`. Nextofflineactiveadmission withthis
exactproof/PL/firmware andvalidatedhostoverlay, thenoneboundedfaulttrial;
activeunderflowNOT_RUN andpostfaultDMAreuseforbiddenbeforefullrestore.


KASLI04 activefaultattempt (2026-10-21): intendedunderflowqualificationFAIL.
Exactlabidle/artifactsadmitted,freshidlePASS,34BtraceuploadACK,oneshotarm
250000cyclesACK;startNACK/DMAError, noRTIOUnderflowmarker. Active/trigger/drain
notproved. NoDMAretry/reset/erase/reuse beforefullrestore. Genericstatus
PLcorrect/reset0/RXup1,admissioncauseunknown;1msminmargin vs1.5msrequestonly
hypothesis. BothrestoresPASS (04clock/route/mode10;GenesyslocalCoreDMA/debug/
Ethernet192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites.
Evidence `evidence/kasli04-lab-active-rejected-2026-10-21`. Nextofflineexact
admission-reason/read-onlypostrejectioncountertelemetry;no loweredchecks
oridenticalblindactive retry.


Activefaultfailurecountercapture (2026-10-21,offline): onchildfailure existing
leasedUARTnowreads2boundedreadonlyIsamples beforeouterrestoration, records
allDMA/arm/AXI/TTL/statefields andstabilityflag withoutrequiringidleorclaiming
PASS. Originalchildexceptionpreserved ifsamplingfails; noreset/clear/erase/
retry/play/armwrites.3session+3idleprobetestsPASS,compile/diffPASS. Normal
firmware/PL/baselinesunchanged,noHWaccess. Exactadmissioncause stillunknown;
nextisolatedlab-onlycallback telemetry forready/time/lastadmissionstep,
keepingnormalbackendimplementationandchecksunchanged. No blindHWretry.


Labadmissioncallbacktelemetry (2026-10-21,offline): generatedlab-onlywrapper
forwardsoriginalbackendcallbacks,records laststep/ready/time/now/requested/
lastMMIO onrejectonly. NoextraMMIO/timecalls;CPUoverhead acknowledged. Normal
firmware.c/backend/runtime unchanged.8caseC differentialPASSmatchingreturn/
fault/mockI/Ocounts,3overlay+4admission+3sessiontestsPASS. NewA53labELFbuilt
PASS; oldlabimagesnowrefused byhashguard. Normal04profilepreflightPASS. NoHW
access. Evidence `evidence/kasli04-lab-admission-offline-2026-10-21`. Next
newphysicalidlecounter/DIO/snapshot/restoration forchangedELF beforeactive
attempt;oldidleproofcannotqualifythisELF,minimumstartmargin unchanged.


Newlabadmissionfirmwareidle (2026-10-21): physicalPASS TSC/reset/DIO and
2readonlyidle samples ready1/epoch1,allDMA/arm/fault/counters/AR/RLAST0,
edges32stable. Noarm/playback. ExactnewELFboundtoidleproof;oldproofnotreused.
BothrestoresPASS (04clock/route/mode10;GenesyslocalCoreDMA/debug/Ethernet
192.168.2.3),leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-lab-admission-idle-2026-10-21`. Nextoneactiveattempt
withthisexactproof torecordadmissionreason;no loweredchecks/reuse.


KASLI04 exactactiveadmissionreason (2026-10-21): intendedfaulttestFAIL,
ready1/timeOK/step2firsttimecheck;now47553449704,requested47553567008,
remaining117304mu < unchanged1000000minimum. Initial1.5ms leadlost1.382696ms
beforeadmission. Postfailure2samplesarmed1/active0/accepted0/trigger0/AR0/
RLAST0/edges32stable, noactiveunderflowproved. BothrestoresPASS,leasesreleased,
no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-lab-admission-reason-2026-10-21`. Experimentinitiallead now
3ms;backendminimum1ms/hardwarehold2ms unchanged. Nextboundedtrialmustprove
admission/activehold/drain/nativefault/TTLsilence; no outcomeassumed.


KASLI04 activeDMAunderflow (2026-10-21): physicalPASS exactnewlabidleproof/
PL/firmware. One2msAXIholdarm,3msinitiallead,backend1msminimumunchanged;
admissionACK,active+holding/trigger1 observed. Nativecompletionraw4/channel0/
ts51188039120 matcheskernelRTIOUnderflow/upstreamAUXstatus. AR5/RLAST5drained,
TTLedges32unchanged,accepted/completed1/1. Postfault2samplesready0/epoch1/
active0/pending1/armed0/holding0/faulted1/raw4;noreset/erase/retry/reuse.
BothrestoresPASS,04clock/route/mode10,GenesyslocalCoreDMA/debug/Ethernet
192.168.2.3;leasesreleased,no01/03/Flash/OTP/SD/GenesysSiwrites. Evidence
`evidence/kasli04-active-underflow-2026-10-21`. Singlecontrolledfaultproof,
notarbitraryfaultrecovery/phase/jitter. Nextconsolidatelabreproducer/status
andremainingintegrationgaps;normalpinnedprofileunchanged.


## Clean-checkout CPU1 build — 2026-10-21

Two clean detached worktrees and fresh output directories compile CPU1
successfully with the committed Cargo lockfile and shared verified toolchains.
Optional Rust path remapping removes checkout paths, but ELF PT_LOAD comparison
still differs by 62 bytes. Fixed-metadata experiment also failed and was reverted.
Build PASS, bit-identical reproducibility FAIL; no rebuilt image was loaded.
Qualified worker and both boards remain unchanged. See docs/CLEAN_BUILD.md and
evidence/kernel-clean-build-2026-10-21. Next: binary-difference diagnosis and
clean-checkout CPU0/SD bridge builds; end-to-end release/cold boot remain pending.


## Clean CPU0 / SD package — 2026-10-21

Clean-worktree CPU0 compilation and six Rust service tests PASS. Fresh CPU1 SD
bridge embeds the rebuilt worker byte-exactly at 0x20200000; all 33 worker CSR
registers preserved by debug PL. Bootgen packaging and partition-header readback
PASS with existing qualified PMU/FSBL/PL. Candidate build/release-sd-package-
2026-10-21/boot.bin is NOT hardware-qualified; no SD/card/board access occurred.
CPU1 62-byte load-segment difference remains unresolved. Evidence:
evidence/release-package-2026-10-21; recipe docs/CLEAN_BUILD.md.


## Candidate consistency/provenance — 2026-10-21

Offline verifier checks all candidate artifact hashes and exact PL/FSBL/PMU
roles against the qualified normal profile: PASS. Three tests cover tampering,
missing inputs and swapped roles. Original PS XSA/SDT/toolchain manifest hashed;
FSBL DDR source equals tracked board source. Provenance remains PARTIAL for
original FPGA/installed AMD source state. Single-codegen-unit scratch builds
also differ; tracked recipe unchanged. No hardware/card/flash/OTP access.
See docs/CLEAN_BUILD.md and release-package/kernel-codegen-repro evidence.


## Current installed source inventory — 2026-10-21

Offline snapshot records clean port/ARTIQ/Migen revisions and all 84,410 regular
files (1,438,248,478 bytes) in installed AMD embeddedsw, plus links/directories.
Compressed inventory and checksums: evidence/release-sources-2026-10-21.
Three snapshot tests PASS. Present-day inventory is complete for the selected
roots; historical PS/PL/PMU/FSBL build provenance remains PARTIAL. No hardware
access or baseline changes. Full release recipe still requires rebuilding reused
components against captured sources; see docs/CLEAN_BUILD.md.


## PMU/FSBL rebuild — 2026-10-21

Clean-source boot-firmware build PASS using inventoried AMD sources and original
PS XSA. Generated SDT/PS init and board DDR source equal the old inputs. New FSBL
(AArch64 entry0xfffc0000) and PMU (MicroBlaze entry0xffdc0050) differ from the old
qualified ELFs; no hardware-equivalence claim. New freshboot candidate packaging
and partition-header readback PASS, coldboot NOT_RUN. Existing-output refusal
added to build script and checked offline. Evidence boot-firmware-rebuild-
2026-10-21; no hardware/card/flash/OTP access or baseline replacement.


## Dell remote rebuild — 2026-10-21

First remote Vivado run completed exit0; routed implementation reports PASS:
setup1.900ns/hold0.016ns/pulse2.500ns, no internal unconstrained endpoints,
complete routing, known RTSTAT-10 only. Existing external IO delay limitations
remain. Retrieved28files hash-exact. Combined strict result NOT_QUALIFIED because
upgrade_ip changed six disabled SD0 delay parameters/XCI checksum. Exact diff
saved; fresh retry pins post-upgrade XCI explicitly. Four checker tests PASS.
Evidence dell-vivado-2026-10-21; no board access or qualified baseline changes.


## Pinned-IP Dell rebuild PASS — 2026-10-21

Second fresh remote Vivado build PASS under strict checks: exit0,28fileshash-
verified,16inputshashesunchanged, setup1.900/hold0.016/pulse2.500ns, complete
routing and RTSTAT-10 warning only. Existing IO timing limits remain explicit.
Bitstream SHA1dc6364737e322022819a22c6561257fe8d10e9a24f436fda70571fcbd96e243.
Candidate and separate restoration files staged with hashes; bounded JTAG plan
in docs/CANDIDATE_JTAG.md, hardware execution NOT_RUN. No board access/baseline
change. Evidence dell-vivado-2026-10-21/pinned-ip-rebuild and candidate-jtag-plan.


## Fresh candidate JTAG hardware PASS — 2026-10-21

New rebuilt PMU/FSBL + strict Dell PL + clean-built CPU0/CPU1 loaded physically.
DHCP192.168.2.3, CoreDMA physical TTL loopback/analyzer/MonInj (nine debug/DMA
scenarios including ring wrap) and Ethernet20/20ICMP+1,129,210byteTCPecho PASS.
Old pinned baseline restored and same physical/debug/network checks PASS.
Genesys lease held124.298s across entire session; released after restoration.
Six wrapper lifecycle/lease/timeout tests and offline preflight PASS. NoKasli/
Si/SD/flash/OTP access; normal profile unchanged. Cold SD boot still NOT_RUN.
Evidence candidate-runtime-hardware-2026-10-21; docs/CANDIDATE_JTAG.md reproducer.


## Extended fresh candidate hardware PASS — 2026-10-21

ThreeCoreDMAcycles/21artiq_run:216physicalpulses/432edges, tight64ns/error/
persistence/storelimit controlsPASS. Threeexceptioncycles/30artiq_run: catch/
reraise/finally/overflow/uncaughtkernel/RPC/RTIO and immediatefreshkernelrecovery
PASS; counter5800591559->8264718883. Post-error candidate TTL/DMA/analyzer/
MonInj/Ethernet PASS. Old baseline restored+samechecksPASS,192.168.2.3; shared
lease174.637s thenreleased. NoKasli/Si/card/flash/OTP. Evidence candidate-extended-
hardware-2026-10-21. Coldboot/DDRsoak/remoteDRTIO/clockphase remainoutside thissuite.
Next consolidate source-to-artifact recipe; no further repeatedHWregression needed
without a new implementation change or concrete concern.


## Fresh source HDL generation — 2026-10-21

build_rtio_debug.sh now supports --generate-only and explicit ARTiq/Migen/MiSoC/
LiteX source paths, threads1..16. Clean checkout24e04e4 regenerates exact baseline
HDL/XDC/CSR/init bytes without invoking Vivado;42first-stageCDC regs. Tclonly
maxThreads2->8 differs. XCI componentvaluesunchanged but metadata changes recorded,
not accepted as identical upgradebehavior. Source pins/generation hashes captured.
Combined recipe docs/BUILD_RECIPE.md; remote submission/normalization automation
and original PS/emptyhost provenance remain open. NoHW access or new FPGA build.


## Reusable remote job pipeline — 2026-10-21

remote_rtio_build.py prepare/submit/status/collect implemented. Separate PSIP
normalization requires explicit outputhash selection beforebuild. SharedDelllock,
uniquejobdir,input/transferchecks,failedbuildlogretention and strictresultchecks.
SixofflinecontrolsPASS. First freshsource normalization submitted/hashtransferPASS
but waits behind another shared-lock build; normalization/synthesis resultPENDING.
NoHWaccess. Evidence remote-submission-2026-10-21. Next collect/diff normalization,
then explicitly pin selectedIP for full source-generated build.


## Qualified-input SD package and normalization review — 2026-10-21

Exact extended-JTAG-qualified roles packaged with byte-matched CPU1 SD payload:
BOOT.BIN da5874c3dd15150353bd43ff2ac52420c0a357955a08ac506b7f04d8ad13e029.
Packaging/readback and two guard tests PASS; coldboot/SDbridge startup NOT_RUN.
No card write. Reusable make package-local-candidate added.
Remote generate-only PS normalization completed but retains six disabledSD0tap
values differing from knownpostbuildXCI. Noautoacceptance; PS-IP-synthesis stage
added and freshretry queued under sharedDelllock. Full top-level sourcebuild
not yet launched. No HW access; normalbaseline unchanged.


## Serialized SD CPU payload check — 2026-10-21

BOOT.BIN sameSHAda5874c3...; five PHT checksums/bounds/chain PASS. Serialized
CPU1bridge120B@0x20000000, worker86024B@0x20200000, CPU0application416264B@0x0
match exact file-backed ELF bytes. Three corruption/chain/CPU controls PASS.
BSS initialization, FSBL/PMU/PL equality and coldboot remain outside thischeck.
makepackagecandidate now includes CPU payload verification. PS-IP-synth job still
waitssharedDelllock; no bypass/noHWaccess. Evidence qualified-sd-package-2026-10-21.


## Source PS normalization and full remote source build — 2026-10-21

PS-IP-synth normalization PASS, exact byte-match to JTAG-qualified XCI1712fe0f...
4a2f304d, explicitly selected. Full clean-generated source job artiq-source-build-
20261021 submitted/transferPASS and RUNNING; all16effectiveinputs equal prior
qualified Delljob. Relevant tracked CPU0/CPU1/boardboot sources still match
referencebuildcommits. Prior two Dell.bit files rawconfig3202404B identical,
metadata timestamps differ; two .bit parser controls PASS. Newbuild finalresult
and payloadcomparison PENDING. NoHWaccess/baselinechanges. Evidence source-
release-chain-2026-10-21 and remote-submission/ps-synth-retry.


Evidence preservation fix2026-10-23: Git text normalization altered one CRLF
byte in newly committed guard-restoration analyzer.bin. Original working/output
bytes and raw-inventory hash remained intact. Mark *.bin binary and recommit
exact original1200bytes/SHAf90cf774...18781; prior commit preserved, not rewritten.
No hardware/test rerun or altered physical result.
