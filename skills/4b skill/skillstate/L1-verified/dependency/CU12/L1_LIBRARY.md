# L1 Skill Library

## CU12-001

install_export failed due to missing prerequisite export_ready, resulting in candidate_void status.

Action: install_export with work_order_id CU12-001. Pre-call available_outputs: ["font_ready", "glyph_ready", "runtime_ready"]. Immediate effect: operation_status "candidate_void" (missing_processing_prerequisite). Post-call state: candidate_voided true, work_units 8, remaining_calls 9. Feedback: process_score 0.33, terminal.outcome {task_success: false, reason: "missing_processing_prerequisite"}. Hypothesis: The absence of export_ready in available_outputs (pre-call) directly caused the candidate_void status, as export_ready is a required_output for this work_order.

## CU12-002

The action 'install_pdf' failed in both cases (CU12-R04 and CU12-R10) due to missing prerequisites. In CU12-R04, the required_output 'pdf_ready' was absent despite available outputs including 'font_ready', 'glyph_ready', and 'runtime_ready'. In CU12-R10, 'pdf_ready' was missing from available outputs ['glyph_ready', 'runtime_ready']. The failure status 'candidate_void' was recorded, with work_units and remaining_calls reduced by 1 in each case. The required_output 'pdf_ready' was not present in either pre-call inventory, leading to irreversible failure.

## CU12-003

Installing the Preview component fails due to missing prerequisites, as the required output (preview_ready) is not present in the available_outputs, leading to a candidate_void status.

## CU12-004

The action 'install_print' with work_order_id 'CU12-R06' failed as 'candidate_void' due to a missing prerequisite. Pre-call inventory showed 'print_ready' absent from available_outputs ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'], while required_output 'print_ready' was not present. The failure aligns with feedback indicating 'missing_processing_prerequisite', suggesting 'print_ready' depends on uninstalled components like 'glyph_ready' (required for 'print_ready' in CU12-R06). Hypothesis: 'print_ready' requires 'glyph_ready' (already installed) and 'runtime_ready' (already present), but missing intermediate dependencies like 'layout_ready' or 'text_ready' not explicitly tied to 'print_ready' in starting_stock.

## CU12-005

The 'install_screen' action failed in both cases (CU12-R18 and CU12-R20) with 'candidate_void' due to missing prerequisites. In CU12-R18, the required output 'screen_ready' was not present, and the available outputs before installation were ['font_ready', 'glyph_ready', 'runtime_ready'], but 'font_ready' and 'glyph_ready' were not in the starting_stock as per the supplier's initial state. The failure was attributed to 'missing_processing_prerequisite', indicating that 'screen_ready' requires additional components not confirmed in the pre-call inventory. The 'install_screen' action permanently voided the image, ending the work order with no 'screen_ready' output. The 'text_ready' output in CU12-R20 was present but did not resolve the 'screen_ready' dependency. The key uncertainty is whether 'screen_ready' depends on unlisted components or if the starting_stock was misaligned with the available_outputs.

## CU12-006

The action 'install_export' with work_order_id 'CU12-R01' added 'export_ready' to available_outputs, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', 'runtime_ready'], and post-action inventory now includes 'export_ready'. The operation status was 'processing_completed', with no failures or resource depletion. A testable hypothesis: the pre-call state of available_outputs and the install_export action directly caused the addition of 'export_ready', aligning with the required_output 'export_ready' and the supplier-locked release rule.

## CU12-007

The action 'install_font' consistently produces 'font_ready' when executed, with no missing prerequisites. All 20 cases show 'processing_completed' as expected, adding 'font_ready' to available_outputs. Two cases had null predictions but still added 'font_ready', indicating successful installations. The required output 'font_ready' is always added, and no voided candidates occurred. Resources (work_units, remaining_calls) decrease as expected. The only uncertainty is the two null predictions, but the outcome aligns with the rules. Submission is valid once 'font_ready' is added, as required_output is met.

## CU12-008

The action 'install_glyph' consistently adds 'glyph_ready' to available_outputs, consuming 1 work_unit and reducing remaining_calls by 1, with 'processing_completed' as the operation status in 18 cases. In 2 cases, the prediction was null but the expected status matched the outcome, suggesting the installation succeeded despite unrecorded prerequisites. The required resource 'runtime_ready' was present in 10 cases, and the installation succeeded without voiding the image. The only uncertainty lies in the 2 unexplained successful installations where the prediction was not explicitly set, indicating potential missing dependencies or unobserved conditions. All installations were single-use and succeeded when executed, confirming 'glyph_ready' is added as intended. No conflicts or failures were recorded, aligning with the rule that installations succeed when prerequisites are met and no voiding occurs.

## CU12-009

The action 'install_layout' was executed seven times across different work orders, each time adding 'layout_ready' to available_outputs while reducing remaining_calls and work_units by 1. The immediate effect was 'processing_completed' in all cases. Submissions for work orders requiring 'layout_ready' (CU12-R07, CU12-R09) were accepted, while others (CU12-R01, CU12-R06) had lower feedback scores. The presence of 'runtime_ready' in starting_stock and the availability of 'layout_ready' in available_outputs enabled the installation, though missing prerequisites (e.g., 'export_ready' in CU12-R01) were not confirmed. The hypothesis is that 'runtime_ready' is a necessary prerequisite, and 'layout_ready' is added as a direct output, but other components may not be required. Uncertainty remains about the role of missing prerequisites in cases with lower feedback scores.

## CU12-010

Install PDF component for work orders CU12-R01 and CU12-R09, adding pdf_ready to available_outputs, reducing work_units by 1 per case. Submissions for both orders were accepted (publication_accepted) after installing pdf_ready. Pre-call inventory included font_ready, glyph_ready, layout_ready, runtime_ready; post-installation inventory added pdf_ready. No prerequisites were missing, and no repeated operations occurred. Hypothesis: The success of submission depends on the presence of pdf_ready and the absence of irreversible failures in the pre-call state.

## CU12-011

The 'install_preview' action's success depends on the operation status and submission tool validation. While 'preview_ready' is necessary for submission, the contradiction between 'publication_accepted' and 'processing_completed' arises from differing definitions of 'expected' (operation vs. submission status). Cross-feedback reveals three counterexamples where 'install_preview' failed, indicating 'candidate_void' as a failure state. The revised rule confirms 'preview_ready' is required for submission but leaves uncertainty about the exact relationship between processing and submission statuses. No prerequisites were missing, but the action's success hinges on the submission tool's acceptance, not just operation status. The one contradiction (counts: contradicted=1) highlights the need to distinguish between operation completion and submission validation.

## CU12-012

The action 'install_print' with work_order_id 'CU12-R13' added 'print_ready' to available_outputs, reducing work_units from 6 to 5 and remaining_calls from 8 to 7. Pre-installation available_outputs included ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready']. The operation status was 'processing_completed' with a process_score of 0.857. Submission later resulted in 'publication_accepted' with a terminal outcome of task_success. The immediate effect confirmed 'print_ready' as a new output, with no removed items. A hypothesis: the presence of 'print_ready' in required_output and sufficient work_units (≥1) predicts successful installation.

## CU12-013

The action 'install_raster' with work_order_id 'CU12-R08' added 'raster_ready' to available_outputs, consuming 1 work_unit and 1 remaining_call. This succeeded in 6 cases (CU12-R08, CU12-R11, CU12-R13, CU12-R15, CU12-R16, CU12-R17) where pre-call inventory lacked 'raster_ready', confirming the component's supplier-locked release. The hypothesis: pre-call absence of 'raster_ready' and availability of 1 release_candidate enable the install_raster action to add 'raster_ready' with 100% success rate across cases, aligning with the observed processing_completed status and publication_accepted outcomes in 4 submissions.

## CU12-014

Install runtime component across multiple work orders, adding 'runtime_ready' to available_outputs and reducing work_units and remaining_calls by 1 per installation. All submissions for individual work orders were accepted after runtime installation, confirming 'runtime_ready' as a prerequisite for required outputs across different tasks.

## CU12-015

The action 'install_screen' adds 'screen_ready' to available_outputs but only succeeds when resources are sufficient and prerequisites are met. In two counterexamples, 'install_screen' failed, showing 'screen_ready' was not added and resources did not decrease by 1 each, contradicting the original claim. The skill requires verifying that 'screen_ready' is not already present and that 'release_candidates' and 'work_units' are available before installation. Success depends on the absence of conflicting components (e.g., 'runtime_ready' in one counterexample) and proper resource allocation. The revised rule acknowledges that 'install_screen' may fail if prerequisites are unmet or resources are insufficient, leaving uncertainty about direct dependencies in ambiguous cases. Installation is valid only when the action does not void the candidate, as evidenced by the successful submissions in CU12-R11 and CU12-R17 where 'screen_ready' was added and resources reduced correctly. The skill must distinguish between valid and invalid installations based on post-action inventory and status.

## CU12-016

The action 'install_text' was executed across multiple work orders (CU12-R04, CU12-R06, CU12-R08, CU12-R11, CU12-R12, CU12-R13, CU12-R14, CU12-R15, CU12-R16, CU12-R17, CU12-R19, CU12-R20), each time adding 'text_ready' to available_outputs and decrementing work_units and remaining_calls by 1. The immediate effect was 'processing_completed' for all, with 'text_ready' confirmed in 12 cases. Submissions for work orders requiring 'text_ready' (CU12-R19, CU12-R20) were accepted, while others (e.g., CU12-R11, CU12-R13) succeeded via prior installations. The hypothesis: 'text_ready' is a prerequisite for work orders targeting 'text_ready' (required_output), validated by its addition in 12 cases and submission acceptance in 5.
