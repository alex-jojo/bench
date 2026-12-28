# L1 Skill Library

## CU01-001

Install Export failed due to missing prerequisite, voiding candidate status.

Action: install_export with work_order_id CU01-R02. Immediate effect: candidate_void (operation_status). Pre-call inventory: available_outputs [glyph_ready, runtime_ready]. Required output export_ready absent. Resources: work_units 9 → 8, remaining_calls 10 → 9. Feedback: missing_processing_prerequisite. Hypothesis: Export requires unmet dependencies (e.g., glyph_ready or runtime_ready not sufficient), but starting_stock only confirms runtime_ready. No outputs added/removed. Voided due to incomplete prerequisites, not resource depletion.

## CU01-002

The 'install_pdf' action failed in all four cases with 'candidate_void' status due to missing prerequisites. Each case had a distinct required_output (font_ready, pdf_ready, raster_ready, text_ready), but the action attempted to install PDF without the necessary components. The pre-call available_outputs included 'runtime_ready' but lacked other required dependencies, leading to failure. Resources decreased (work_units: -1, remaining_calls: -1) and the work_order ended. The immediate effect was no new outputs added, as the installation was voided due to missing prerequisites.

## CU01-003

Installing the Preview component failed in three cases (CU01-R06, CU01-R08, CU01-R12) due to missing prerequisites, resulting in 'candidate_void' status. Each attempt reduced work_units by 1 and remaining_calls by 1, with available_outputs remaining unchanged. The failure was attributed to 'missing_processing_prerequisite', indicating that required dependencies for Preview installation were not present in the pre-call inventory. The required outputs for these cases (glyph_ready, layout_ready, preview_ready) were not aligned with the installed action, suggesting a mismatch between target components and actionable prerequisites.

## CU01-004

The 'install_screen' action was attempted on work_order_id 'CU01-R18', targeting 'screen_ready', but failed with 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included 'glyph_ready', 'raster_ready', and 'runtime_ready'. The failure reason 'missing_processing_prerequisite' indicates an unconfirmed dependency. The action consumed 1 work_unit and 1 remaining_call, leaving 8 work_units and 9 remaining_calls. The required_output 'screen_ready' was not achieved, and the work_order ended with 'candidate_voided'.

## CU01-005

The action 'install_export' with work_order_id 'CU01-R01' added 'export_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', 'runtime_ready', 'text_ready'], and the operation succeeded with processing_completed. The required_output 'export_ready' was fulfilled, but no further actions were taken due to the submission tool's pending acceptance. A hypothesis: the presence of 'export_ready' in available_outputs confirms the successful installation of the Export component, as no prerequisites were missing and the operation status aligns with the required_output.

## CU01-006

The action 'install_font' with work_order_id 'CU01-R01' added 'font_ready' to available_outputs, reducing remaining_calls by 1 (from 11 to 10) and work_units by 1 (from 9 to 8). This installation succeeded in all 14 cases, producing 'font_ready' in 14 instances. Submissions for 'font_ready' (work_order_id 'CU01-R03') were accepted with 100% success rate. The immediate effect was confirmed by state_diff showing 'font_ready' added across all cases, with no irreversible failures. The hypothesis is that the pre-call inventory (e.g., 'runtime_ready' present in 7 cases) and correct work_order_id allowed the locked Font component installation to succeed, producing 'font_ready' as required.

## CU01-007

The action 'install_glyph' was successfully executed across 19 out of 20 cases, adding 'glyph_ready' to available_outputs when 'runtime_ready' was present. One case contradicted expectations (prediction 'publication_accepted' vs. expected 'processing_completed'), and one case had an unresolved prediction (null). 'Runtime_ready' was a required prerequisite in 19 cases, but its presence alone was not sufficient to guarantee success in all scenarios. The installation consumed 1 work unit and reduced remaining_calls by 1 in consistent cases, with no voids or conflicts recorded. The only uncertainty involved a case where the prediction failed to align with the expected outcome, and a case with an unexplained null prediction. The key dependency on 'runtime_ready' was validated across most examples, though exceptions remained unexplained. The required_output 'glyph_ready' was confirmed in 10 cases, and submissions for 10 work orders resulted in 'publication_accepted' after installation. The remaining 10 cases showed no conflicts but lacked explicit submission outcomes. The one contradicted case and one unknown case suggest unresolved conditions in the system's logic for this action.

## CU01-008

Install Layout component to add layout_ready, reducing resources and enabling submission. Consistent in 3 cases, 1 unknown. In_bucket shows Layout installation adds layout_ready with varying starting_stock (no ready components, runtime_ready present) and resource changes (work_units 7→8). Cross_feedback confirms processing_completed in all cases. Required_output layout_ready is directly enabled by install_layout, with no conflicting prerequisites. Resource limits and work_order binding are respected. Submission depends on all requested outputs being ready. Uncertainty remains about runtime_ready's role in one case. Testable pre-call: install_layout with work_order_id <current> and available_outputs including font_ready, glyph_ready, runtime_ready, text_ready.

## CU01-009

The action 'install_pdf' added 'pdf_ready' to available_outputs, reducing work_units from 6 to 5 and remaining_calls from 8 to 7 in both cases (CU01-R01 and CU01-R09). Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'], with no missing prerequisites. Immediate effect: 'pdf_ready' was added, and submissions for both work orders (CU01-R01 and CU01-R09) were accepted as 'publication_accepted'. Hypothesis: Pre-call availability of non-PDF components and sufficient work_units (≥6) predict successful 'install_pdf' with no voiding, validated by two identical case outcomes.

## CU01-010

The action 'install_preview' with work_order_id 'CU01-R11' added 'preview_ready' to available_outputs, reducing work_units from 6 to 5 and remaining_calls from 8 to 7. The operation succeeded as processing_completed, confirming the locked Preview component was installed. Pre-call inventory included 'font_ready', 'glyph_ready', 'runtime_ready', 'screen_ready', and 'text_ready', with no missing prerequisites. The hypothesis is that the presence of required_output 'preview_ready' and sufficient work_units (≥1) enabled the installation, aligning with the observed processing_completed status.

## CU01-011

The action 'install_print' with work_order_id 'CU01-R13' added 'print_ready' to available_outputs, reducing remaining_calls from 10 to 9 and work_units from 8 to 7. The operation status was 'processing_completed', and submission resulted in 'publication_accepted'. Pre-call inventory included 'glyph_ready', 'raster_ready', and 'runtime_ready'; 'print_ready' was newly added. Hypothesis: The presence of 'print_ready' in available_outputs and remaining_calls=9 predict successful submission, though missing 'text_ready' or 'layout_ready' could delay final validation.

## CU01-012

The action 'install_raster' added 'raster_ready' to available_outputs, decreased work_units by 1 and remaining_calls by 1, with all 9 cases showing 'processing_completed' status. The immediate effect confirmed raster_ready as a new output in 9 instances, with no failures or voids recorded. Pre-call inventory for available_outputs included 'glyph_ready' and 'runtime_ready' in 7 cases, while 'font_ready' and 'text_ready' were absent. The action's success depended on the presence of 'runtime_ready' in starting_stock, which was confirmed in 7 cases. A hypothesis: installing raster adds raster_ready to available_outputs when runtime_ready is present, consuming 1 work_unit and 1 remaining_call, with no prerequisites beyond the locked component.

## CU01-013

The action 'install_runtime' was executed across 10 distinct work orders (CU01-R01 to CU01-R19), each adding 'runtime_ready' to available_outputs while decrementing work_units by 1 and remaining_calls by 1. All 10 installations succeeded (processing_completed), and subsequent submissions for each work order (targeting unique required_outputs like export_ready, font_ready, etc.) were accepted (publication_accepted). The shared prerequisite 'runtime_ready' was added to all cases, with no missing inputs or resource failures. The immediate effect was consistent: 'runtime_ready' added, work_units: -1, remaining_calls: -1, and submission success for each task. A testable hypothesis is that 'runtime_ready' is a universal prerequisite for all required_outputs, though each work order's specific target remains independent.

## CU01-014

The action 'install_screen' with work_order_id 'CU01-R11' added 'screen_ready' to available_outputs, reducing work_units from 7 to 6 and remaining_calls from 9 to 8. This succeeded in all three cases (CU01-R11, CU01-R16, CU01-R17) where required_output was 'screen_ready' and starting_stock lacked it. Pre-call inventory in CU01-R11 had ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready'], and in CU01-R16 had ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready']. The immediate effect was 'processing_completed' with no failures, confirming screen_ready was added when prerequisites (work_units ≥1, release_candidates ≥1) were met. Hypothesis: Installing 'screen_ready' succeeds when required_output matches and resources are sufficient, as evidenced by three successful installations across different work_orders with identical outcomes.

## CU01-015

The action 'install_text' consistently adds 'text_ready' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1 across 13 work orders. All installations completed without failure, as prerequisites were met and single-use constraints were respected. Final submissions for 'text_ready' were accepted (publication_accepted) in 8 cases and processing_completed in 5, aligning with the required_output. However, 4 predictions contradicted expected outcomes (e.g., 'publication_accepted' vs. 'processing_completed'), and 6 cases remain unverified due to incomplete data. The rule holds that 'text_ready' is reliably added when installed, but uncertainty persists in scenarios where predictions diverge from expected results. The final submission validated the component's readiness, confirming the skill's effectiveness in 13 cases with partial ambiguity in 6.
