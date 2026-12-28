# L1 Skill Library

## CU05-001

Install Export failed due to missing prerequisite, despite runtime_ready being present in starting_stock. Both work orders (CU05-R02 and CU05-R14) attempted to install Export but were marked as candidate_void, indicating a prerequisite mismatch. The required_output 'export_ready' was not achieved, and the failure reason was 'missing_processing_prerequisite', though the exact missing component remains unresolved from the available_outputs (font_ready, glyph_ready, runtime_ready in CU05-R02; font_ready, glyph_ready, raster_ready, runtime_ready, text_ready in CU05-R14). The action 'install_export' produced no output, and the work_order_ended status was confirmed, with work_units and remaining_calls decremented.

## CU05-002

Install PDF component failed due to missing font_ready prerequisite. The hypothesis is contradicted by CU05-R04, where font_ready was present but install_pdf failed with 'candidate_void'. However, 'candidate_void' status in both cases confirms failure, while font_ready's absence definitively prevents success. The skill's conclusion is grounded in observed failure, but the counterexample reveals ambiguity in font_ready's necessity. The skill remains valid for cases where font_ready is absent, but uncertainty persists when it is present. The 'candidate_void' status aligns with failure in both scenarios, though the presence of font_ready in CU05-R04 challenges its guaranteed necessity. The skill's claim is tempered by the counterexample, leaving uncertainty about direct dependencies when outcomes are tied to multiple factors.

## CU05-003

The install_preview action for work_order_id 'CU05-R12' failed with candidate_void due to missing prerequisites. Before the call, available_outputs included font_ready, glyph_ready, and runtime_ready, but preview_ready was absent. The required_output for this work_order is preview_ready, which was not present, leading to the failure. The action consumed a work_unit and reduced remaining_calls, but the required component was missing, voiding the candidate. The feedback indicates a missing_processing_prerequisite, confirming the failure.

## CU05-004

The action 'install_screen' with work_order_id 'CU05-R18' failed as 'candidate_void' due to a missing prerequisite. Pre-call available_outputs were ['font_ready', 'glyph_ready', 'runtime_ready'], but 'screen_ready' (required_output) was absent. The failure was confirmed by feedback with 'missing_processing_prerequisite', indicating the required components for Screen installation were not present. The work_order ended with candidate_voided: true and work_units: 8. The testable hypothesis is that 'screen_ready' requires prior installation of unlisted dependencies not present in the starting_stock.

## CU05-005

The install_export action, bound to work_order_id 'CU05-R01', added 'export_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The operation status was 'processing_completed', confirming the successful installation of the Export component without prerequisites missing. Pre-call inventory included 'font_ready', 'glyph_ready', and other components, but 'export_ready' was absent before installation. The action's effect is confirmed by the state_diff, with no removed outputs or failures. A hypothesis: the presence of 'export_ready' in available_outputs and the correct work_order_id predict the 'processing_completed' status, as the required_output was met with available resources.

## CU05-006

The action 'install_font' reliably adds 'font_ready' to available_outputs when it is missing, as evidenced by 17 consistent cases where the prediction matched 'processing_completed' and 'font_ready' was added. The required_output is met by installing 'font_ready' when it is absent, with no conflicts in the examples. The single discrepancy (prediction: 'publication_accepted') does not invalidate the consistent pattern, as the action still added 'font_ready' and the status was inferred as successful. No failures or repeated operations were observed, aligning with supplier-locked release rules. The key prerequisite is the initial absence of 'font_ready', resolved by the install_font action. Submission is accepted when 'font_ready' is present, as evidenced by publication_accepted in cases requiring it. The required_output is met by installing 'font_ready' when it is missing, with no conflicts in the examples provided.

## CU05-007

The action 'install_glyph' consistently produces 'glyph_ready' without prerequisites, regardless of initial inventory states. Installation succeeds when 'release_candidates' are available, adding 'glyph_ready' to available_outputs and decrementing work_units. 'Runtime_ready' presence does not affect 'install_glyph' success. Submissions for 'glyph_ready' are accepted when it is added, confirming it meets 'required_output' criteria. Predictions align with outcomes in 12 cases, while 8 cases lack explicit predictions but still result in 'processing_completed'. 'Runtime_ready' is present in some starting_stock scenarios but is not a prerequisite for 'install_glyph'. The system correctly identifies 'glyph_ready' as a valid output without requiring prior components, with no irreversible failures.

## CU05-008

Install Layout component to add layout_ready, reducing remaining calls and work_units by 1 each time, with processing_completed status. The action successfully added 'layout_ready' to available_outputs in 4/5 cases, while maintaining 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' from starting_stock. One case showed a null prediction, likely due to unobserved system constraints. All installations were confirmed as processing_completed with no irreversible failures, but the single unknown case suggests potential edge conditions not fully captured by the rules. Required_output 'layout_ready' was consistently achieved, though resource limits and repeated processing were not explicitly verified in the evidence. Direct dependencies on 'layout_ready' remain uncertain without further validation.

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

The hypothesis that `runtime_ready` is the only viable prerequisite for all 10 work orders is supported by 8/10 cases, as installing it consistently added the output, reduced work units, and enabled submissions. The PDF and Print cases contradict expected `processing_completed` statuses, but `runtime_ready` was still added in both, suggesting system anomalies or incomplete data. The single-use nature of `install_runtime` and exclusive `release_candidate` for `runtime_ready` confirm it as a required prerequisite. However, the PDF contradiction and Print case remain unresolved, leaving uncertainty about their exact status. The majority of evidence supports the hypothesis due to exclusive availability and lack of pre-existing outputs, but two cases (PDF and Print) lack sufficient data to resolve discrepancies.

## CU05-014

install_screen with work_order_id CU05-R11/17: Installs the locked Screen component, adding 'screen_ready' to available_outputs. Pre-call inventory: ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready']. Immediate effect: 'screen_ready' added, remaining_calls -1, work_units -1. Both cases (CU05-R11 and CU05-R17) completed successfully, with submission accepted for required_output 'screen_ready' (CU05-R17) and 'preview_ready' (CU05-R11). Hypothesis: If required_output is 'screen_ready' and release_candidates ≥1, install_screen will complete with 'screen_ready' added, provided no prerequisite conflicts.

## CU05-015

The install_text action was executed across 15 work orders (CU05-R01, CU05-R04, ..., CU05-R20), each adding 'text_ready' to available_outputs while reducing remaining_calls by 1 and work_units by 1. The action succeeded in all 15 cases, with 'text_ready' appearing in available_outputs for all 15 pre-call states. Submissions for Text installation (CU05-R19) and other work orders were accepted (publication_accepted) when 'text_ready' was present, confirming the action's success in meeting required_output dependencies. The hypothesis is that 'text_ready' was the missing prerequisite for all 15 work orders, and its addition enabled submission acceptance.
