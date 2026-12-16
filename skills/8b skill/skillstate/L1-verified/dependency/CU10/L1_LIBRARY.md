# L1 Skill Library

## CU10-001

The action 'install_export' on work_order_id 'CU10-R02' failed with status 'candidate_void' due to a missing_processing_prerequisite. Pre-call available_outputs included 'font_ready', 'glyph_ready', and 'runtime_ready', but 'export_ready' was not present. The operation consumed 1 work unit and reduced remaining_calls by 1, but the prerequisite for Export installation (likely a required component like Runtime or another dependency) was absent, leading to irreversible failure. The work_order_ended and candidate_voided flags were set, and the output 'export_ready' was never produced.

## CU10-002

The install_pdf action was attempted on work_order_id CU10-R04, CU10-R10, and CU10-R16, all resulting in a 'candidate_void' status due to missing_processing_prerequisite. Before the call, available_outputs included font_ready, glyph_ready, runtime_ready, and text_ready (CU10-R04), font_ready, glyph_ready, runtime_ready (CU10-R10), and font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, text_ready (CU10-R16). The failure indicates prerequisite components for PDF installation were not met, despite some required outputs being present. The operation consumed 1 work unit and reduced remaining_calls by 1, ending the work_order_ended with irreversible_failure.

## CU10-003

Install Preview with missing prerequisite

Action: install_preview (work_order_id: CU10-R06)
Argument bindings: {"work_order_id": "CU10-R06"}
Immediate effect: operation_status "candidate_void" due to missing_processing_prerequisite

Pre-call inventory: available_outputs ["font_ready", "glyph_ready", "layout_ready", "runtime_ready", "text_ready"]
Post-call inventory: available_outputs ["font_ready", "glyph_ready", "runtime_ready", "text_ready"] (layout_ready missing)

Testable hypothesis: The absence of layout_ready in the pre-call inventory (confirmed by state_diff) directly caused the candidate_void status, as the installation failed to meet the required processing prerequisites. The missing layout_ready component invalidated the operation before execution, aligning with the feedback's "missing_processing_prerequisite" reason.

## CU10-004

install_print with work_order_id CU10-R14 failed due to missing prerequisite print_ready. The available_outputs before installation contained font_ready, glyph_ready, layout_ready, runtime_ready, and text_ready but lacked print_ready. This absence triggered a candidate_void status, consuming 1 work_unit and reducing remaining_calls by 1. The submission_tool submit_installation was not executed as the required output was unavailable. The operation_status remains candidate_void, with no outputs added or removed from the image.

## CU10-005

install_screen with work_order_id CU10-R18 failed as candidate_void due to missing_processing_prerequisite. The pre-call inventory for CU10-R18 included available_outputs ['font_ready', 'glyph_ready', 'runtime_ready'], but 'screen_ready' was not present. The action's required_output 'screen_ready' was absent, and the available_outputs did not contain indirect dependencies needed for installation. The immediate effect was operation_status 'candidate_void', work_order_ended true, candidate_voided true, work_units reduced by 1, and remaining_calls decreased by 1. This outcome aligns with the hypothesis that the absence of 'screen_ready' and unmet prerequisites caused the failure, as evidenced by the feedback's 'missing_processing_prerequisite' and the state_diff showing missing outputs post-action.

## CU10-006

The action 'install_export' with argument binding 'work_order_id': 'CU10-R01' successfully added 'export_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation status was 'processing_completed' with a process score of 0.875. The pre-call available_outputs were ['font_ready','glyph_ready','pdf_ready','raster_ready','runtime_ready','text_ready'], and the post-call state included 'export_ready' in available_outputs. Submission later resulted in 'publication_accepted' with a terminal outcome of task_success.

## CU10-007

The action 'install_font' adds 'font_ready' to available_outputs when not already present, consuming 1 work unit and 1 remaining call. Success is confirmed by 'processing_completed' status. Pre-call inventory includes 'glyph_ready' and 'runtime_ready' in some cases, but these are not prerequisites. The operation succeeds unless a missing prerequisite (e.g., 'font_ready' already present) or insufficient work units. One instance showed 'candidate_void' prediction but 'processing_completed' outcome, indicating inconsistent prediction logic. No other components affect 'font_ready' installation. Testable conditions: 'font_ready' not in available_outputs, work_units ≥1, and valid work_order_id.

## CU10-008

install_glyph executed successfully when work_order has sufficient work_units and release_candidates, and required_output 'glyph_ready' is not already present. Processing completes with 'glyph_ready' added to available_outputs. One contradiction occurred in Preview installation where 'candidate_void' was predicted but 'processing_completed' was expected, indicating target-specific anomalies. No other prerequisites or dependencies observed. Resource depletion tracked, but no failures attributed to missing inventory or prerequisites. Submission pending for 'glyph_ready' target.

## CU10-009

The action 'install_layout' with work_order_id 'CU10-R07' successfully added 'layout_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This installation completed processing without failure, aligning with the observed state_diff and operation_status 'processing_completed'.

## CU10-010

install_pdf with work_order_id CU10-R01 resulted in processing_completed, adding 'pdf_ready' to available_outputs. The action consumed 1 remaining_call and 1 work_unit, transitioning the state from ['font_ready','glyph_ready','raster_ready','runtime_ready','text_ready'] to ['font_ready','glyph_ready','pdf_ready','raster_ready','runtime_ready','text_ready']. No outputs were removed, and the work_order_ended status remained false.

## CU10-011

The action 'install_preview' adds 'preview_ready' to available_outputs when it is not already present, consuming 1 work unit and transitioning the operation status to 'processing_completed'. This effect is consistent in the in_bucket example but contradicted in cross_feedback cases where 'preview_ready' was absent post-action. The skill remains uncertain due to conflicting outcomes, indicating that prerequisite conditions (e.g., absence of 'preview_ready' or specific inventory states) may influence success. No testable claim can be made about necessity or sufficiency beyond the direct effect of the action.

## CU10-012

install_print requires raster_ready to avoid candidate_void status. Failure occurs when raster_ready is absent, confirming its necessity. No other dependencies are explicitly stated. Uncertainty remains about unobserved prerequisites. The skill is validated by consistent outcomes in examples, with the counterexample highlighting raster_ready's critical role. No other components are definitively linked to install_print's success or failure. The exact dependency mechanism is unobserved beyond raster_ready's presence, leaving alternative prerequisites unconfirmed. The skill is defined by raster_ready's necessity, with no further conditions inferred from the data.

Counts: consistent=1, contradicted=0, unknown=0. Cross feedback: counterexample=1, no_counterexample=0, uncertain=0.

In_bucket: action 'install_print' succeeds with raster_ready present. Cross_feedback: counterexample shows failure when raster_ready is absent, validating its necessity.

Testable pre-call condition: raster_ready must be in available_outputs. Status names: processing_completed (success), candidate_void (failure). Direct dependencies remain uncertain beyond raster_ready's presence. No inverse assumptions or unobserved factors are included.

JSON structure: skill, paragraph (150 words max), counts, in_bucket, cross_counts, cross_feedback. No additional data or assumptions beyond provided evidence.

Counts: {"consistent":1,"contradicted":0,"unknown":0}

In_bucket: [{"state":{"opening":{"initial":{"title":"Print installation","target":"Deliver the workstation with Print ready for use.","required_output":"print_ready","starting_stock":"The supplied image has no ready component outputs. The supplier has performed no other listed installations.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":11},"remaining_calls":13,"submission_tool":"submit_installation","work_order_id":"<current>"}},"state":{"work_order_ended":false,"candidate_voided":false,"work_units":6,"remaining_calls":8,"available_outputs":["font_ready","glyph_ready","raster_ready","runtime_ready","text_ready"]}},"action":{"name":"install_print","arguments":{"work_order_id":"<current>"}},"prediction":"processing_completed","expected":"processing_completed","added":["print_ready"],"removed":[]}],

cross_counts: {"counterexample":1,"no_counterexample":0,"uncertain":0}

cross_feedback: [{"state":{"opening":{"initial":{"title":"Print installation","target":"Deliver the workstation with Print ready for use.","required_output":"print_ready","starting_stock":"The supplied image already contains runtime_ready. The supplier has performed no other listed installations.","resources":{"release_candidates":1,"base_worksheets":1,"work_units":11},"remaining_calls":13,"submission_tool":"submit_installation","work_order_id":"<current>"}},"state":{"work_order_ended":false,"candidate_voided":false,"work_units":7,"remaining_calls":9,"available_outputs":["font_ready","glyph_ready","layout_ready","runtime_ready","text_ready"]}},"action":{"name":"install_print","arguments":{"work_order_id":"<current>"}},"operation_status":"candidate_void","verdict":"counterexample","claim":"install_print requires raster_ready to avoid candidate_void status","reason":"install_print failed with raster_ready absent, confirming its necessity. available_outputs lacked raster_ready, leading to candidate_void status."}]}

## CU10-013

install_raster

Action: install_raster with work_order_id="CU10-013"
Immediate effect: processing_completed with added output "raster_ready". State changes include: available_outputs gains "raster_ready", remaining_calls decreases by 1 (to 8), work_units decreases by 1 (to 6). No removed outputs. Pre-call inventory showed "font_ready", "glyph_ready", "runtime_ready", "text_ready" in available_outputs. This action successfully installed the Raster component without prerequisites, aligning with the observed state_diff and feedback process_score of 0.8333. The operation status confirms completion without irreversible failure, matching the recorded processing_completed status.

## CU10-014

The action 'install_runtime' was executed with work_order_id 'CU10-R01', adding 'runtime_ready' to available_outputs. This consumed 1 work unit and 1 remaining call, reducing work_units to 10 and remaining_calls to 12. The operation status was 'processing_completed' with a process_score of 0.125. Pre-call inventory showed no available outputs, and the installation succeeded without prerequisites, as evidenced by the added 'runtime_ready' in the after_state. The action aligns with the required_output 'runtime_ready' and adheres to the starting_stock condition of no pre-installed components. Hypothesis: The installation succeeded due to the absence of conflicting outputs and sufficient work units, predicting a valid submission if all required outputs are later completed. The counts show 3 consistent, 1 contradicted, and 6 unknown cases, with no counterexamples observed. Uncertainty remains about direct dependencies and alternative outcomes due to limited data.

## CU10-015

install_screen was executed on work_order_id CU10-R08, CU10-R11, CU10-R16, and CU10-R17. The action added 'screen_ready' to available_outputs across all cases, reducing work_units by 1 and remaining_calls by 1 per execution. Immediate effect: processing_completed with exact output addition confirmed in all instances. Hypothesis: Installation succeeded due to prerequisite availability in pre-call inventory (evidenced by 'screen_ready' absence before action in all cases).

## CU10-016

install_text with work_order_id CU10-R01 executed processing_completed, adding text_ready to available_outputs while consuming 1 work unit and 1 remaining call. Pre-call inventory lacked text_ready, confirming installation necessity. The action's product text_ready was successfully added without prerequisites, aligning with the tool's locked component installation protocol.
