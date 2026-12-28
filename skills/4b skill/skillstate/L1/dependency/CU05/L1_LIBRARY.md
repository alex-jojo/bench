# L1 Skill Library

## CU05-001

Install Export failed due to missing prerequisite, despite runtime_ready being present in starting_stock. Both work orders (CU05-R02 and CU05-R14) attempted to install Export but were marked as candidate_void, indicating a prerequisite mismatch. The required_output 'export_ready' was not achieved, and the failure reason was 'missing_processing_prerequisite', though the exact missing component remains unresolved from the available_outputs (font_ready, glyph_ready, runtime_ready in CU05-R02; font_ready, glyph_ready, raster_ready, runtime_ready, text_ready in CU05-R14). The action 'install_export' produced no output, and the work_order_ended status was confirmed, with work_units and remaining_calls decremented.

## CU05-002

Install PDF component failed due to missing font_ready prerequisite. The action 'install_pdf' was attempted on two separate work orders (CU05-R04 and CU05-R10), both resulting in 'candidate_void' status. Pre-call available_outputs for CU05-R04 included font_ready, glyph_ready, runtime_ready, and text_ready, while for CU05-R10 only glyph_ready and runtime_ready were present. The required_output 'pdf_ready' could not be fulfilled in either case because font_ready was absent in the second case and already installed in the first but the action failed due to missing dependencies. The immediate effect was a 'candidate_void' status with work_units reduced by 1 in each case. The hypothesis is that font_ready must be installed before pdf_ready, as evidenced by the 'missing_processing_prerequisite' feedback.

## CU05-003

The install_preview action for work_order_id 'CU05-R12' failed with candidate_void due to missing prerequisites. Before the call, available_outputs included font_ready, glyph_ready, and runtime_ready, but preview_ready was absent. The required_output for this work_order is preview_ready, which was not present, leading to the failure. The action consumed a work_unit and reduced remaining_calls, but the required component was missing, voiding the candidate. The feedback indicates a missing_processing_prerequisite, confirming the failure.

## CU05-004

The action 'install_screen' with work_order_id 'CU05-R18' failed as 'candidate_void' due to a missing prerequisite. Pre-call available_outputs were ['font_ready', 'glyph_ready', 'runtime_ready'], but 'screen_ready' (required_output) was absent. The failure was confirmed by feedback with 'missing_processing_prerequisite', indicating the required components for Screen installation were not present. The work_order ended with candidate_voided: true and work_units: 8. The testable hypothesis is that 'screen_ready' requires prior installation of unlisted dependencies not present in the starting_stock.

## CU05-005

The install_export action, bound to work_order_id 'CU05-R01', added 'export_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The operation status was 'processing_completed', confirming the successful installation of the Export component without prerequisites missing. Pre-call inventory included 'font_ready', 'glyph_ready', and other components, but 'export_ready' was absent before installation. The action's effect is confirmed by the state_diff, with no removed outputs or failures. A hypothesis: the presence of 'export_ready' in available_outputs and the correct work_order_id predict the 'processing_completed' status, as the required_output was met with available resources.

## CU05-006

The action 'install_font' was executed across multiple work orders (CU05-R01 to CU05-R20), adding 'font_ready' to available_outputs in all cases. Each installation reduced remaining_calls by 1 and work_units by 1, with 'processing_completed' status. For work orders requiring 'font_ready' as the required_output (CU05-R03, CU05-R19), submission was accepted (publication_accepted). The consistent addition of 'font_ready' confirms its successful installation across all cases, with no failures or repeated operations. The key prerequisite was the absence of 'font_ready' in the initial state, which was resolved by the install_font action.

## CU05-007

The action 'install_glyph' was executed for work_order_id 'CU05-R01' to 'CU05-R20', each time adding 'glyph_ready' to available_outputs and decrementing work_units and remaining_calls by 1. Immediate effect: 'processing_completed' for all 20 cases. Submissions for 10 work_orders (CU05-R01, CU05-R03, CU05-R05, CU05-R07, CU05-R09, CU05-R11, CU05-R13, CU05-R15, CU05-R17, CU05-R19) resulted in 'publication_accepted', confirming 'glyph_ready' met required_output criteria. Pre-call inventory included 'runtime_ready' in 10 cases and 'no ready components' in 10 cases. All 20 install_glyph operations succeeded without prerequisites missing, as evidenced by consistent 'processing_completed' status and no irreversible failures.

## CU05-008

Install Layout component to add layout_ready, reducing remaining calls and work_units by 1 each time, with processing_completed status. The action successfully added 'layout_ready' to available_outputs in all 5 cases, while maintaining 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' from starting_stock. Feedback scores varied (0.625-0.833) but all installations were confirmed as processing_completed with no irreversible failures.

## CU05-009

Install PDF component and submit work order for PDF readiness.

Action: install_pdf with work_order_id CU05-R01 and CU05-R09. Immediate effect: Added 'pdf_ready' to available_outputs, reduced remaining_calls by 1 (from 8→7) and work_units by 1 (from 6→5) for both cases. Submissions for both work orders resulted in 'publication_accepted' with 'pdf_ready' confirmed. Pre-call inventory (remaining_calls=8, work_units=6) predicted processing success. Hypothesis: Pre-call state with 8 remaining calls and 6 work units predicts 'processing_completed' for install_pdf, leading to 'publication_accepted' on submission.

## CU05-010

Install Preview component, adding preview_ready to available_outputs, reducing remaining_calls by 1 and work_units by 1. The installation of Preview (install_preview) succeeded with processing_completed, producing preview_ready. Pre-call available_outputs included font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, text_ready. No outputs removed. Resource costs: remaining_calls=7→6, work_units=5→4. The action's success depends on the presence of required_output=preview_ready and available_release_candidates=1, which were satisfied.

## CU05-011

The action 'install_print' with work_order_id 'CU05-R13' added 'print_ready' to available_outputs, reduced remaining_calls by 1 (from 8 to 7) and work_units by 1 (from 6 to 5). Pre-call inventory included 'font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', and 'text_ready'. The operation status was 'processing_completed', indicating successful installation without prerequisites missing. Hypothesis: The pre-call inventory's presence of 'print_ready' and sufficient work_units (≥1) predicts successful installation, though resource depletion after submission remains unconfirmed.

## CU05-012

The action 'install_raster' was executed in 8 distinct cases, each adding 'raster_ready' to available_outputs while decrementing remaining_calls and work_units by 1. Immediate effects included 'raster_ready' being added to the image, with no removals or failures. Pre-call inventory for each case confirmed 'raster_ready' was absent, and the action succeeded in all 8 instances. The hypothesis is that installing 'raster_ready' when it is not already present (as confirmed by pre-call available_outputs) adds it to the image and consumes one work unit and remaining call, aligning with the observed processing_completed status and added output.

## CU05-013

The action `install_runtime` was executed across 10 parallel work orders (CU05-R01 to CU05-R19), each requiring the `runtime_ready` component. This installation added `runtime_ready` to available_outputs in all cases, reduced remaining_calls by 1, and decreased work_units by 1 per call. Submissions for all work orders were accepted (`publication_accepted`), confirming the presence of `runtime_ready` as a prerequisite for their respective required_outputs. The pre-call inventory (no ready outputs) and the single-use nature of the `install_runtime` action directly enabled the successful completion of all 10 work orders. Hypothesis: The absence of pre-existing outputs and the exclusive availability of one `release_candidate` for `runtime_ready` ensured that installing it was the only viable path to meet all required_outputs.

## CU05-014

install_screen with work_order_id CU05-R11/17: Installs the locked Screen component, adding 'screen_ready' to available_outputs. Pre-call inventory: ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready']. Immediate effect: 'screen_ready' added, remaining_calls -1, work_units -1. Both cases (CU05-R11 and CU05-R17) completed successfully, with submission accepted for required_output 'screen_ready' (CU05-R17) and 'preview_ready' (CU05-R11). Hypothesis: If required_output is 'screen_ready' and release_candidates ≥1, install_screen will complete with 'screen_ready' added, provided no prerequisite conflicts.

## CU05-015

The install_text action was executed across 15 work orders (CU05-R01, CU05-R04, ..., CU05-R20), each adding 'text_ready' to available_outputs while reducing remaining_calls by 1 and work_units by 1. The action succeeded in all 15 cases, with 'text_ready' appearing in available_outputs for all 15 pre-call states. Submissions for Text installation (CU05-R19) and other work orders were accepted (publication_accepted) when 'text_ready' was present, confirming the action's success in meeting required_output dependencies. The hypothesis is that 'text_ready' was the missing prerequisite for all 15 work orders, and its addition enabled submission acceptance.
