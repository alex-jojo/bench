# L1 Skill Library

## CU09-001

The action 'install_export' on work_order_id 'CU09-R02' failed with 'candidate_void' due to missing prerequisites. Pre-call inventory showed 'glyph_ready' and 'runtime_ready' available, but 'export_ready' was absent. The required output 'export_ready' was not present in starting_stock or available_outputs, violating the supplier-locked release rule. This voided the installation attempt, as the missing prerequisite (export_ready) could not be inferred from other outputs. The hypothesis is that the absence of 'export_ready' in pre-call inventory (confirmed by case_outcomes) directly caused the failure, aligning with the 'missing_processing_prerequisite' feedback. The immediate effect was the voiding of the candidate, with no outputs added or removed.

## CU09-002

The action `install_pdf` failed with `candidate_void` in both cases (CU09-R04 and CU09-R10) due to missing prerequisite `font_ready`. Before the call, `font_ready` was present in CU09-R04 but absent in CU09-R10. The failure status `candidate_void` indicates the required prerequisite was unmet, leading to no output changes. Resources: 1 work unit and 1 remaining call depleted. Required output `pdf_ready` was not achieved due to missing dependency `font_ready`.

## CU09-003

Install Preview failed due to missing prerequisite, voiding candidate status and depleting resources.

## CU09-004

The action 'install_print' on work orders CU09-R06 and CU09-R14 failed with 'candidate_void' due to missing 'print_ready'. Pre-call available_outputs included 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready', but 'print_ready' was absent. Both attempts consumed a work unit and ended the work order, as 'print_ready' was not present in starting_stock or available_outputs. The failure was attributed to a missing processing prerequisite, not depleted resources, with no outputs added or removed. Submission was not attempted due to the voided candidate status.

## CU09-005

The action 'install_raster' on work orders CU09-R16 and CU09-R20 failed with 'candidate_void' due to missing prerequisites. Pre-call available outputs included 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' (but not 'raster_ready' for CU09-R16). The required output 'raster_ready' was absent, and 'text_ready' was present in CU09-R20. Both attempts voided the candidate status, with resource costs (work_units -1, remaining_calls -1) recorded. The failure was attributed to 'missing_processing_prerequisite', indicating unresolved dependencies for 'raster_ready' despite 'runtime_ready' being present.

## CU09-006

The action 'install_screen' with work_order_id 'CU09-R18' failed as 'candidate_void' due to missing prerequisites. Pre-call available_outputs were ['glyph_ready', 'runtime_ready'], but 'screen_ready' was absent. The installation voided the only image, consuming 1 work_unit and 1 remaining_call. The failure reason 'missing_processing_prerequisite' indicates that 'screen_ready' was not present in the pre-call inventory, despite 'runtime_ready' being available. The required_output 'screen_ready' was not met, leading to no output changes. Hypothesis: The absence of 'screen_ready' in pre-call inventory directly caused the candidate_void status, as the installation required it as a prerequisite.

## CU09-007

Install Export component (CU09-R01) with work_order_id 'CU09-R01' using 1 work unit and 1 call. The action added 'export_ready' to available_outputs, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The installation succeeded (processing_completed) with no prerequisites missing, as 'export_ready' was not present pre-call. The immediate effect confirmed 'export_ready' as a new output. A hypothesis: pre-call absence of 'export_ready' and the single release_candidate enabled this installation, aligning with the supplier-locked requirement. Submission later accepted (publication_accepted) but this step only validates the installation's success.

## CU09-008

The action 'install_font' was executed across 20 cases, each adding 'font_ready' to available_outputs while decrementing remaining_calls and work_units by 1. Pre-call inventory included 'glyph_ready' and 'runtime_ready' in 19 cases, with 'font_ready' added in all 20. The immediate effect was 'processing_completed' for all, confirming the Font component's installation. No prerequisites were missing, and no resource depletion occurred. The hypothesis is that installing Font adds 'font_ready' to available outputs, reducing remaining_calls and work_units by 1, validated across 20 cases with consistent outcomes.

## CU09-009

The action 'install_glyph' consistently adds 'glyph_ready' to available_outputs across 20 work orders, reducing remaining_calls and work_units by 1 each time. In 17 cases, 'glyph_ready' was confirmed as part of processing_completed, while 3 cases had unresolved predictions (null). The required_output for each task (e.g., 'export_ready', 'font_ready') is separate from 'glyph_ready', which was installed regardless of the target output. While 10 submissions were accepted after 'glyph_ready' was confirmed, the hypothesis that 'glyph_ready' is a required component for all submissions is untested, as its installation was not a prerequisite for any required_output. Uncertainty remains in 3 cases where predictions failed or were unobserved. The rule that 'glyph_ready' is a required component for submissions is supported by 17 cases but unproven in 3, leaving direct dependencies unclear.

## CU09-010

The action 'install_layout' with work_order_id 'CU09-R01' added 'layout_ready' to available_outputs, reducing work_units from 8 to 7 and remaining_calls from 10 to 9. This installation succeeded (processing_completed) with a feedback score of 0.571, confirming the addition of 'layout_ready' as a new output. The pre-call inventory included 'font_ready', 'glyph_ready', and 'runtime_ready', while the post-installation state added 'layout_ready' to the available_outputs set. The operation did not void any candidates or trigger irreversible failure, aligning with the recorded processing status.

## CU09-011

install_pdf is a single-use, supplier-locked operation that permanently adds 'pdf_ready' to available_outputs, but its success depends on pre-call availability of 'release_candidates' (counted down per use) and 'work_units' (decremented per attempt). Two counterexamples show that 'install_pdf' can fail despite absent 'pdf_ready' due to resource constraints: (1) 'candidate_void' occurred with sufficient 'release_candidates' (1) and 'work_units' (11), and (2) a failed installation violated the 'single-use' rule. The revised rule acknowledges that 'install_pdf' requires 'release_candidates' and 'work_units' for success, not prior outputs. Uncertainty remains about whether 'candidate_void' reflects a failed installation or a temporary state before submission. A testable condition: if 'release_candidates' or 'work_units' are insufficient pre-call, 'install_pdf' fails. This was unobserved in examples, leaving direct dependencies unresolved.

## CU09-012

The action 'install_preview' with work_order_id 'CU09-R11' added 'preview_ready' to available_outputs, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The installation succeeded, confirming 'preview_ready' as a new output. Submission later accepted the target 'Deliver the workstation with Preview ready for use.' A hypothesis: the presence of 'preview_ready' and sufficient work_units (≥5) predicts successful installation and submission. However, a counterexample shows 'candidate_void' status contradicts success, indicating the hypothesis is incomplete. The revised rule: 'preview_ready' and ≥5 work_units are necessary but not sufficient; further checks are required. The skill's rules state installation voids the image on failure, but the state shows success despite the void status, highlighting uncertainty in dependencies.

## CU09-013

The action 'install_print' with work_order_id 'CU09-R13' added 'print_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The install succeeded as 'processing_completed', confirming 'print_ready' was newly produced. Pre-call available_outputs included font_ready, glyph_ready, layout_ready, pdf_ready, raster_ready, and runtime_ready. Submission later accepted 'print_ready' as 'publication_accepted', but immediate effect only reflects the installation's success. The required_output 'print_ready' was fulfilled via this install, with no missing prerequisites in the pre-call state.

## CU09-014

Install Raster component (action: install_raster, arguments: {"work_order_id": "CU09-R13"})

Immediate effect: Added "raster_ready" to available_outputs (pre-call: ["font_ready","glyph_ready","layout_ready","pdf_ready","runtime_ready"] → post-call: +"raster_ready"). Reduced remaining_calls (8 → 7) and work_units (6 → 5). Submission for "raster_ready" (required_output) was accepted (publication_accepted). Prerequisites: No missing inventory (all starting_stock components absent). No repeated operations or resource depletion. Testable hypothesis: Pre-call inventory of "raster_ready" absent and work_units ≥1 predicts successful install_raster with processing_completed.

## CU09-015

The install_runtime action successfully added 'runtime_ready' to available_outputs across 10 parallel work orders, reducing remaining_calls and work_units by 1 each time. All 10 submissions for individual work orders were accepted (publication_accepted), confirming that 'runtime_ready' met the required_output for each case. The immediate effect included 'runtime_ready' in available_outputs for all 10 cases, with no failures or voids recorded. A testable hypothesis is that 'runtime_ready' is a shared prerequisite for the other components, but each work order's success depends on its own required_output being fulfilled independently. In 7 cases, predictions matched expected outcomes, while 3 cases showed inconsistent predictions (null vs. processing_completed), suggesting potential system errors in tracking progress for those specific work orders. The presence of 'runtime_ready' in all 10 cases confirms its role as a foundational prerequisite, though its exact dependency on other components remains unverified due to incomplete data.

## CU09-016

install_screen was called four times (CU09-R08, CU09-R11, CU09-R16, CU09-R17) across four parallel work orders, each adding 'screen_ready' to available_outputs (state_diff: added ['screen_ready']), reducing remaining_calls by 1 (from 9→8) and work_units by 1 (from 7→6) per call. All four installations resulted in 'processing_completed' with no failures, but only two submissions (CU09-R11 and CU09-R17) were accepted (publication_accepted). The action's immediate effect was adding 'screen_ready' to available_outputs, with no removed outputs. Pre-call inventory for each case varied but included 'runtime_ready' or no ready outputs, and all four installations succeeded without voiding candidates. The hypothesis is that 'screen_ready' was successfully installed in all four cases due to available release_candidates and sufficient work_units (11→6).

## CU09-017

The action 'install_text' was executed across multiple work orders (CU09-R04, CU09-R06, CU09-R08, CU09-R11, CU09-R12, CU09-R14, CU09-R16, CU09-R17, CU09-R19, CU09-R20), each time adding 'text_ready' to available_outputs. Each installation consumed 1 work_unit and reduced remaining_calls by 1. The immediate effect was the addition of 'text_ready' in all cases, with no failures. Submissions for work orders requiring 'text_ready' (CU09-R19) were accepted, confirming the output's readiness. The success of 'install_text' relied on available release_candidates and sufficient work_units, with no missing prerequisites in the pre-call inventory. A testable hypothesis is that the presence of 1 release_candidate and ≥1 work_unit ensures 'install_text' succeeds, as observed in all 10 cases.
