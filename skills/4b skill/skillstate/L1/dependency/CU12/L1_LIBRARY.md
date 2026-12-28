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

The action 'install_font' was executed across 20 cases, each adding 'font_ready' to available_outputs. Pre-call inventory included 'glyph_ready' and 'runtime_ready' in all cases. The operation successfully completed in all 20 instances, reducing remaining_calls by 1 and work_units by 1 per call. Submissions for 7 cases resulted in 'publication_accepted' for required outputs, while 13 cases ended with 'processing_completed' without submission. No prerequisites were missing, and all installations were single-use with no voided candidates.

## CU12-008

The action 'install_glyph' was executed for work orders CU12-R01 to CU12-R20, adding 'glyph_ready' to available_outputs in each case. Each call consumed 1 work_unit and reduced remaining_calls by 1, with no failures. The operation status was 'processing_completed' across all instances, confirming successful installation of the Glyph component. The pre-call inventory included 'runtime_ready' in 10 cases and 'glyph_ready' in 10 cases, with no conflicts. The immediate effect was the addition of 'glyph_ready' to available_outputs, and submissions for 10 work orders were accepted, indicating fulfillment of required outputs. No prerequisites were missing, as all installations were single-use and succeeded without voiding the image.

## CU12-009

The action 'install_layout' was executed seven times across different work orders (CU12-R01, CU12-R06, CU12-R07, CU12-R08, CU12-R09, CU12-R14, CU12-R16), each time adding 'layout_ready' to available_outputs while reducing remaining_calls and work_units by 1. The immediate effect was 'processing_completed' with 'layout_ready' added in all cases. Submissions for work orders requiring 'layout_ready' (CU12-R07, CU12-R09) were accepted, while others (CU12-R01, CU12-R06) had lower feedback scores. The hypothesis is that the presence of 'runtime_ready' in starting_stock and the availability of 'layout_ready' in available_outputs enabled the installation, though missing prerequisites (e.g., 'export_ready' in CU12-R01) were not confirmed.

## CU12-010

Install PDF component for work orders CU12-R01 and CU12-R09, adding pdf_ready to available_outputs, reducing remaining_calls by 1 and work_units by 1 per case. Submissions for both orders were accepted (publication_accepted) after installing pdf_ready. Pre-call inventory included font_ready, glyph_ready, layout_ready, runtime_ready; post-installation inventory added pdf_ready. No prerequisites were missing, and no repeated operations occurred. Hypothesis: The success of submission depends on the presence of pdf_ready and the absence of irreversible failures in the pre-call state.

## CU12-011

The action 'install_preview' was executed, adding 'preview_ready' to available_outputs. Pre-call inventory included ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'screen_ready', 'text_ready']. The installation consumed 1 work unit and 1 remaining call, resulting in 'preview_ready' being added. Submission of the work_order (CU12-R11) with 'preview_ready' as the target was accepted, confirming the deliverable's completion. The operation status was 'processing_completed' with no failures, and the submission status was 'publication_accepted'.

## CU12-012

The action 'install_print' with work_order_id 'CU12-R13' added 'print_ready' to available_outputs, reducing work_units from 6 to 5 and remaining_calls from 8 to 7. Pre-installation available_outputs included ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready']. The operation status was 'processing_completed' with a process_score of 0.857. Submission later resulted in 'publication_accepted' with a terminal outcome of task_success. The immediate effect confirmed 'print_ready' as a new output, with no removed items. A hypothesis: the presence of 'print_ready' in required_output and sufficient work_units (≥1) predicts successful installation.

## CU12-013

The action 'install_raster' with work_order_id 'CU12-R08' added 'raster_ready' to available_outputs, consuming 1 work_unit and 1 remaining_call. This succeeded in 6 cases (CU12-R08, CU12-R11, CU12-R13, CU12-R15, CU12-R16, CU12-R17) where pre-call inventory lacked 'raster_ready', confirming the component's supplier-locked release. The hypothesis: pre-call absence of 'raster_ready' and availability of 1 release_candidate enable the install_raster action to add 'raster_ready' with 100% success rate across cases, aligning with the observed processing_completed status and publication_accepted outcomes in 4 submissions.

## CU12-014

Install runtime component across multiple work orders, adding 'runtime_ready' to available_outputs and reducing work_units and remaining_calls by 1 per installation. All submissions for individual work orders were accepted after runtime installation, confirming 'runtime_ready' as a prerequisite for required outputs across different tasks.

## CU12-015

The action 'install_screen' added 'screen_ready' to available_outputs, reducing remaining_calls and work_units by 1 each. Both cases (CU12-R11 and CU12-R17) successfully submitted the work order with 'screen_ready' as the required output, resulting in 'publication_accepted' status. Pre-call inventory included 'font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', and 'text_ready', with 'screen_ready' newly added. The installation validated the prerequisite 'screen_ready' in both cases, confirming no missing inputs or resource depletion.

## CU12-016

The action 'install_text' was executed across multiple work orders (CU12-R04, CU12-R06, CU12-R08, CU12-R11, CU12-R12, CU12-R13, CU12-R14, CU12-R15, CU12-R16, CU12-R17, CU12-R19, CU12-R20), each time adding 'text_ready' to available_outputs and decrementing work_units and remaining_calls by 1. The immediate effect was 'processing_completed' for all, with 'text_ready' confirmed in 12 cases. Submissions for work orders requiring 'text_ready' (CU12-R19, CU12-R20) were accepted, while others (e.g., CU12-R11, CU12-R13) succeeded via prior installations. The hypothesis: 'text_ready' is a prerequisite for work orders targeting 'text_ready' (required_output), validated by its addition in 12 cases and submission acceptance in 5.
