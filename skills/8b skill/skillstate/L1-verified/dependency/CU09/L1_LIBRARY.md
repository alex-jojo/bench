# L1 Skill Library

## CU09-001

The action 'install_export' with work_order_id 'CU09-R02' failed due to a missing processing prerequisite, resulting in a 'candidate_void' status. The pre-call inventory included 'font_ready', 'glyph_ready', and 'runtime_ready', but 'export_ready' was not present. The tool's installation attempt consumed one work unit and one remaining call, but the prerequisite failure (likely a missing dependency or invalid state) prevented completion. The operation's irreversible failure indicates the installation could not proceed, leaving 'export_ready' unproduced and the work order in a voided state.

## CU09-002

The action 'install_pdf' was executed on work_order_id 'CU09-R04' and 'CU09-R10', resulting in a 'candidate_void' status due to missing_processing_prerequisite. Before the call, available_outputs included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' (for CU09-R04) or 'font_ready', 'glyph_ready', 'runtime_ready' (for CU09-R10), but the required 'pdf_ready' output was absent. The operation consumed 1 work unit and reduced remaining_calls by 1, ending the work_order_ended and candidate_voided flags. The failure was confirmed by terminal.outcome with task_success: false, and the prerequisite 'pdf_ready' was not met, leading to irreversible_failure: true. The exact outputs present before the call were preserved as evidence.

## CU09-003

The action 'install_preview' failed due to a missing prerequisite 'screen_ready'. Pre-call inventory lacked 'screen_ready' in the failed case but included it in the counterexample where installation succeeded. The failure suggests 'screen_ready' is a required dependency for 'preview_ready', as its absence triggered 'candidate_void'. The counterexample's success with 'screen_ready' confirms this dependency. Hypothesis: 'screen_ready' is a necessary prerequisite for 'preview_ready' installation, as its presence enabled successful processing while its absence caused voiding. Uncertainty remains about other potential dependencies not tested in the examples.

## CU09-004

The action 'install_print' on work_order_id 'CU09-R06' failed with 'candidate_void' status due to a missing_processing_prerequisite. The pre-call available_outputs included ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'], but 'print_ready' was absent. This absence invalidated the installation, reducing work_units by 1 and remaining_calls by 1, while marking the work_order as ended and voided.

## CU09-005

The action 'install_raster' was executed on work_order_id 'CU09-R16', resulting in a 'candidate_void' status due to a missing prerequisite. Before the call, available_outputs included ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'screen_ready', 'text_ready'], but 'raster_ready' was absent. The operation consumed 1 work unit and reduced remaining_calls by 1, but failed because the prerequisite for installing 'raster_ready' was not met, as evidenced by the 'missing_processing_prerequisite' feedback. The state transitioned to 'candidate_voided' with work_order_ended set to true, indicating irreversible failure for this task.

## CU09-006

The action 'install_screen' resulted in 'candidate_void' due to a missing prerequisite, but this hypothesis is contradicted by counterexamples where 'install_screen' succeeded with 'layout_ready' and 'text_ready' present. The pre-call inventory lacked 'layout_ready' or 'text_ready' in the original case, yet counterexamples show these components were available and installation completed. This indicates the void status may stem from an unobserved factor, not the absence of those components. The exact dependency remains uncertain, as no single condition explains all outcomes.

## CU09-007

The action 'install_export' requires both 'layout_ready' and 'pdf_ready' in pre-call inventory to achieve 'processing_completed'. The original hypothesis incorrectly included unnecessary prerequisites like 'font_ready' and 'runtime_ready', which were absent in counterexamples yet did not affect outcomes. The counterexample confirms that 'layout_ready' and 'pdf_ready' are both necessary: 'layout_ready' was present but 'pdf_ready' was missing, resulting in 'candidate_void'. Their presence is sufficient for success, while their absence guarantees failure. Work_order_id validity is implicitly necessary but not tested in evidence. Uncertainty remains about potential indirect dependencies or unobserved inventory changes affecting outcomes beyond these two prerequisites. No other components were consistently linked to success or failure in the examples provided.

## CU09-008

Installing 'install_font' when 'font_ready' is absent from available_outputs results in 'processing_completed' with reduced work_units and remaining_calls. This aligns with 17 consistent cases where the Font component was successfully added. One contradiction occurred where 'candidate_void' was predicted instead of 'processing_completed', and one unknown case had no prediction. Pre-call inventory lacking 'font_ready' and matching required_output 'font_ready' are necessary conditions. The presence of other components like 'runtime_ready' or 'glyph_ready' does not affect success, though uncertainty remains about interactions with prior installations like 'install_glyph'.

## CU09-009

The action 'install_glyph' reliably installs the Glyph component, producing 'glyph_ready' and consuming 1 work unit. It operates independently of other components, transitioning the state to include 'glyph_ready' regardless of initial 'runtime_ready' presence. With 18 consistent successes and 2 uncertain cases (null predictions), the operation achieves 'processing_completed' status when successful. Pre-call conditions require available work units and the absence of 'glyph_ready' in the inventory. No explicit prerequisites are needed, though work unit availability is critical. The action remains standalone, with uncertainties limited to cases lacking prediction data.

## CU09-010

The action 'install_layout' with work_order_id 'CU09-R01' added 'layout_ready' to available_outputs, consuming 1 work unit and 1 remaining call. Immediate effect: layout_ready is now present, while font_ready, glyph_ready, and runtime_ready remain. Hypothesis: The pre-call inventory lacked 'layout_ready' (confirmed by state_diff), enabling successful installation without prerequisites. Processing succeeded due to absence of layout_ready and sufficient work units (8 → 7).

## CU09-011

The action 'install_pdf' with work_order_id 'CU09-R01' successfully added 'pdf_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This processing_completed status confirms the PDF component installation, aligning with the required_output 'pdf_ready' and maintaining the inventory snapshot before submission. The operation's exact effect includes the addition of 'pdf_ready' without removals, validated by the state_diff and feedback process_score of 0.7142857142857143.

## CU09-012

install_preview with work_order_id CU09-R11

Preview installation succeeds only when screen_ready is present and sufficient work units remain. The counterexample confirms screen_ready is a necessary prerequisite, as its absence caused candidate_void. The operation_status 'processing_completed' validates success with screen_ready met, while 'candidate_void' indicates failure from missing prerequisites. Work units and calls remain sufficient only when screen_ready is satisfied. The required_output 'preview_ready' depends directly on screen_ready, with no identified alternative paths. Uncertainty persists about unobserved dependencies not present in examples. No inverse assumptions or hidden causes are applied, adhering strictly to observed conditions and inventory changes. The revised rule aligns with both the original example and the counterexample, maintaining consistency with the evidence provided.

## CU09-013

install_print with work_order_id CU09-R13 added print_ready to available_outputs, consumed 1 remaining_call and 1 work_unit, processing_completed, but install_print may fail if print_ready is already present or prerequisites are unmet, leading to candidate_void status in cross_feedback examples with conflicting inventory states and operation statuses. The exact conditions remain uncertain due to inconsistent outcomes between examples, requiring further validation of prerequisite dependencies and resource availability.

## CU09-014

The action 'install_raster' with work_order_id 'CU09-014' successfully added 'raster_ready' to available_outputs, consuming 1 work unit and 1 remaining call. The pre-call inventory lacked 'raster_ready', and the action's success was confirmed by processing_completed status. This aligns with the hypothesis that installing the locked Raster component (prerequisite absent in starting_stock) yields 'raster_ready' when resources (1 work unit) and calls (13 initial) permit, as evidenced by the delta in state_diff and feedback process_score 0.75. The outcome matches the required_output 'raster_ready' for work_order_id 'CU09-R15'.

## CU09-015

The installation of the Runtime component (install_runtime) produces 'runtime_ready' in all cases, consuming 1 work unit and 1 remaining call. Submissions result in 'publication_accepted' when the required_output is fulfilled. The pre-call inventory (empty available_outputs) directly predicts the added 'runtime_ready' output, confirming installation efficacy without prerequisites. Contradictions arise from mismatched required_output fields in examples, suggesting possible data errors. The action is consistently valid, with no failures observed.

## CU09-016

install_screen with work_order_id CU09-R08

Action: install_screen
Arguments: {"work_order_id": "CU09-R08"}
Immediate Effect: processing_completed
- Added outputs: screen_ready
- Removed outputs: none
- Resource changes: work_units -1, remaining_calls -1
- State transition: available_outputs updated to include screen_ready

Hypothesis: The installation of the Screen component succeeded due to the pre-call inventory containing runtime_ready and the availability of work_units, producing the screen_ready output as expected.

## CU09-017

The install_text action was executed across multiple work orders (CU09-R04, CU09-R06, CU09-R08, etc.), adding 'text_ready' to available_outputs in all cases. Each invocation consumed 1 work unit and 1 remaining call, transitioning the state from ['font_ready','glyph_ready','runtime_ready'] to ['font_ready','glyph_ready','runtime_ready','text_ready'] with processing_completed status. The immediate effect consistently showed 'text_ready' as an added output, with no failures recorded, despite varying process_scores (0.5-0.8). The action's success was confirmed by the presence of 'text_ready' in available_outputs post-installation, fulfilling the required_output for Text installation tasks.
