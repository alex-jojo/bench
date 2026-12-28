# L1 Skill Library

## CU02-001

The action 'install_export' with work_order_id 'CU02-001' failed as 'candidate_void' due to a missing processing prerequisite. Pre-call available_outputs were ['glyph_ready', 'raster_ready', 'runtime_ready'], but 'export_ready' was absent. The attempt consumed 1 work_unit and reduced remaining_calls by 1, ending the work_order with candidate_voided: true. The failure confirms 'export_ready' is unattainable without prior installations of dependencies not present in the starting_stock.

## CU02-002

Installing PDF components failed due to missing prerequisites, resulting in candidate_void status. Both cases (CU02-R04 and CU02-R10) attempted install_pdf but failed because required outputs (font_ready and pdf_ready) were not present in available_outputs before the call. The failure was confirmed by terminal.outcome.reason: 'missing_processing_prerequisite', with work_units and remaining_calls reduced by 1 each. The immediate effect was candidate_voided: true, and work_order_ended: true. Pre-call inventory for CU02-R04 included font_ready, glyph_ready, runtime_ready, text_ready; for CU02-R10, glyph_ready, raster_ready, runtime_ready. The hypothesis is that missing font_ready or other dependencies (e.g., glyph_ready) directly caused the void, as these were required for PDF installation but absent in the pre-call state.

## CU02-003

The install_preview action was attempted for four distinct work orders (CU02-R06, CU02-R08, CU02-R12, CU02-R14), each targeting a different required_output (glyph_ready, layout_ready, preview_ready, print_ready). However, all four attempts resulted in 'candidate_void' status due to missing prerequisites. The available_outputs in each case included components like font_ready, glyph_ready, raster_ready, and runtime_ready, but the required_output for each work order was not aligned with the installed component (Preview). The feedback indicates 'missing_processing_prerequisite', suggesting that the prerequisite for installing Preview (not explicitly listed in available_outputs) was unmet, despite the presence of other components. This failure highlights a mismatch between the action's target and the required_output, as well as unmet dependencies for the Preview installation.

## CU02-004

The install_print action on work_order_id CU02-R16 failed with candidate_void due to a missing prerequisite. Pre-call available_outputs included font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, and text_ready, but raster_ready (required_output) was absent. The failure status 'missing_processing_prerequisite' indicates the required component for install_print was not present in the initial inventory. Hypothesis: The absence of raster_ready (a prerequisite for install_print) caused the candidate_void status, as the work_order_ended and candidate_voided flags confirm the action's voided state without completing the required_output.

## CU02-005

The 'install_screen' action on work orders CU02-R18 and CU02-R20 failed with 'candidate_void' due to missing prerequisites. Both attempts required 'screen_ready' (required_output), but available_outputs only included 'glyph_ready' and 'runtime_ready' (CU02-R18) or additional outputs like 'font_ready' and 'text_ready' (CU02-R20). The failure was confirmed by 'missing_processing_prerequisite' feedback, with resource costs of 1 work_unit and 1 remaining_call per attempt. The required 'screen_ready' was not present in starting_stock, and no prior installation of Screen or its dependencies (e.g., 'layout_ready' or 'pdf_ready') was recorded. This suggests a missing direct prerequisite for 'screen_ready' in the work order's context.

## CU02-006

The action `install_export` with argument `work_order_id` set to `CU02-R01` added `export_ready` to available_outputs, reduced remaining_calls by 1 (from 7 to 6) and work_units by 1 (from 5 to 4). The installation succeeded with `processing_completed` status, confirmed by the `export_ready` output. The pre-call inventory included `font_ready`, `glyph_ready`, and other components but not `export_ready`. Submission later accepted the deliverable (`publication_accepted`) with a process score of 1.0. A testable hypothesis: the presence of `export_ready` in available_outputs and sufficient work_units (≥4) predicts `processing_completed` for `install_export` in this work order.

## CU02-007

Install the Font component to add 'font_ready' to available_outputs, decrement remaining_calls by 1, and reduce work_units by 1. This action is valid when 'font_ready' is not already present, as evidenced by 14 cases where the component was installed across 14 work orders with varying starting_stock conditions. The immediate effect is the addition of 'font_ready' to available_outputs, with 12 cases showing 'glyph_ready' and 2 showing 'raster_ready' in available_outputs post-installation. Submissions for work orders requiring 'font_ready' as a required_output were accepted in 10 cases, with 4 cases showing 'font_ready' in available_outputs before submission. The action's success depends on 'font_ready' not being pre-existing, as 7 cases started with 'The supplied image has no ready component outputs' and 7 with 'The supplied image already contains runtime_ready'.

## CU02-008

The action 'install_glyph' was executed for work orders CU02-R01 to CU02-R20, adding 'glyph_ready' to available_outputs in each case. Each installation reduced remaining_calls by 1 and work_units by 1, with operation_status 'processing_completed'. Submissions for work orders CU02-R01, CU02-R03, CU02-R05, CU02-R07, CU02-R09, CU02-R11, CU02-R13, CU02-R15, CU02-R17, and CU02-R19 were accepted, confirming 'glyph_ready' and other required outputs were present. The hypothesis is that the pre-call inventory (e.g., 'runtime_ready' in starting_stock) and successful installation of 'glyph_ready' directly enabled submission acceptance for all targeted work orders.

## CU02-009

install_layout was executed seven times across seven distinct work orders (CU02-R01, CU02-R07, CU02-R08, CU02-R09, CU02-R11, CU02-R16, CU02-R17), each adding 'layout_ready' to available_outputs. The action reduced remaining_calls by 1 (from 13→8) and work_units by 1 (from 11→6) per execution. All seven submissions (submit_installation) were accepted, confirming 'layout_ready' as a required_output in each case. The pre-call inventory in each case lacked 'layout_ready' (except CU02-R08, which already had 'runtime_ready'), but the action successfully installed it. The hypothesis: 'layout_ready' is a prerequisite for submission in all cases, validated by the consistent 'processing_completed' status and 'publication_accepted' outcomes.

## CU02-010

The install_pdf action with work_order_id 'CU02-R01' added 'pdf_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. Both cases (CU02-R01 and CU02-R09) confirmed processing_completed for install_pdf, with 'pdf_ready' present in available_outputs. Submission of work_order_id 'CU02-R01' and 'CU02-R09' resulted in publication_accepted, validating the required_output 'pdf_ready' as a prerequisite. The hypothesis is that installing PDF (install_pdf) directly enables submission when 'pdf_ready' is added, with no missing prerequisites in the pre-call inventory.

## CU02-011

The action 'install_preview' with work_order_id 'CU02-R11' added 'preview_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. Pre-call inventory confirmed 'preview_ready' was absent, and the action succeeded without prerequisites. Hypothesis: The installation succeeded due to available resources and correct work_order_id, with no missing dependencies.

## CU02-012

The install_print action was executed with work_order_id 'CU02-R13', adding 'print_ready' to available_outputs. This action consumed one work_unit and reduced remaining_calls by 1, transitioning available_outputs from ['glyph_ready', 'raster_ready', 'runtime_ready'] to ['glyph_ready', 'print_ready', 'raster_ready', 'runtime_ready']. The operation status was 'processing_completed', with no failures or resource depletion. The pre-call inventory confirmed 'print_ready' was not present, and the action succeeded without prerequisites missing, aligning with the required_output 'print_ready'. A hypothesis: the installation succeeded because the pre-call state included valid resources and no conflicting dependencies.

## CU02-013

Install raster component on workstation, adding 'raster_ready' to available outputs and decrementing remaining calls and work units by 1. This action is valid across 8 distinct work orders (CU02-R02, CU02-R10, CU02-R13, CU02-R14, CU02-R15, CU02-R18, etc.) where 'raster_ready' is required. The operation status is 'processing_completed' in all cases, with 'raster_ready' added to available_outputs and 'work_units' reduced by 1. The hypothesis is that installing raster will succeed when the work_order_id matches the required output's initial configuration and 'raster_ready' is not already present in available_outputs.

## CU02-014

The action 'install_runtime' was executed across 10 distinct work orders (CU02-R01 to CU02-R19), each with a unique target and required_output. Each installation added 'runtime_ready' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The pre-call state for all cases showed empty available_outputs and 11 work_units. The immediate effect of 'install_runtime' was the addition of 'runtime_ready' and depletion of resources, confirming the component's availability. Submissions for 9 of 10 work orders were accepted (publication_accepted), indicating successful fulfillment of required_outputs. The runtime component's installation served as a prerequisite for subsequent installations, though no direct dependency was explicitly stated in the required_output fields.

## CU02-015

The action 'install_screen' with work_order_id 'CU02-015' added 'screen_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready'. Submission for this work_order_id (required_output: 'screen_ready') was accepted, marking the work_order as ended with 'publication_accepted'. The installation succeeded without prerequisites missing, as 'screen_ready' was not already present in the pre-call state.

## CU02-016

The install_text action successfully added 'text_ready' to available_outputs in 13 distinct cases, each consuming one work unit and reducing remaining_calls by 1. Submissions for work orders requiring 'text_ready' (CU02-R19) were accepted after this installation, confirming the component's presence. The repeated addition of 'text_ready' across different work orders (CU02-R01, CU02-R04, etc.) validates its availability, though no single installation was repeated. The final submission (CU02-R19) succeeded when 'text_ready' was present, aligning with the required_output specification.
