# L1 Skill Library

## CU03-001

The action 'install_export' with work_order_id 'CU03-R02' failed as 'candidate_void' due to a missing prerequisite. Pre-call inventory included 'glyph_ready', 'runtime_ready', and 'font_ready' (from starting_stock), but 'export_ready' was unavailability. The required_output 'export_ready' could not be installed because no prerequisite components (e.g., 'runtime_ready' was present but insufficient for 'export_ready') were confirmed. Immediate effects: work_units decreased by 1 (to 8), remaining_calls decreased by 1 (to 9), and candidate_voided was set to true. Feedback: process_score 0.2857, terminal.outcome task_success false with reason 'missing_processing_prerequisite'.

## CU03-002

The action 'install_pdf' was attempted in three cases (CU03-R04, CU03-R10, CU03-R14) but failed with 'candidate_void' status due to missing prerequisites. In each case, the required_output (font_ready, pdf_ready, print_ready) was already present in available_outputs, but the installation failed because the prerequisite for 'install_pdf' was unmet. The immediate effect was setting 'candidate_voided' to true, reducing 'work_units' by 1, and decrementing 'remaining_calls'. The failure was attributed to 'missing_processing_prerequisite', indicating a missing dependency not explicitly listed in available_outputs.

## CU03-003

The install_preview action on work_order_id 'CU03-R12' failed with operation_status 'candidate_void' due to missing_processing_prerequisite. Pre-call available_outputs lacked 'preview_ready' (required_output), while 'runtime_ready' was present. Four parallel cases (CU03-R06, CU03-R08, CU03-R12, CU03-R16) showed similar failures when installing_preview was attempted on distinct work_orders with varying required_outputs (glyph_ready, layout_ready, raster_ready). The voided status persisted after work_order_ended was set to true, with work_units reduced by 1 and remaining_calls decreased by 1. The hypothesis is that the required_output for preview installation is missing in all four cases, leading to the candidate_void status.

## CU03-004

Install Screen failed due to missing prerequisite. Action: install_screen (work_order_id: CU03-R18). Immediate effect: operation_status 'candidate_void' (missing_processing_prerequisite). Pre-call available_outputs: ['font_ready', 'glyph_ready', 'runtime_ready']. Post-call state: work_units 8, remaining_calls 9, candidate_voided true. Required output 'screen_ready' absent in available_outputs. Hypothesis: screen_ready not installed due to missing dependency, leading to candidate_void status.

## CU03-005

The action 'install_export' was executed, adding 'export_ready' to available_outputs. This consumed 1 remaining_call and 1 work_unit, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The operation status was 'processing_completed', and subsequent submission via 'submit_installation' resulted in 'publication_accepted'. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', 'runtime_ready', and 'text_ready'. The Export installation fulfilled the required_output 'export_ready' without prerequisites, as starting_stock had no ready components. A testable hypothesis: the presence of 'export_ready' in available_outputs and sufficient work_units (≥4) predicts successful submission.

## CU03-006

The 'install_font' action reliably adds 'font_ready' to available_outputs across 19 work orders, consuming 1 work unit and reducing remaining_calls by 1. All but one execution resulted in 'processing_completed', with the exception being a 'candidate_void' prediction that contradicts the expected outcome. The consistent addition of 'font_ready' confirms its reliable installation as a prerequisite, validated by submissions for work orders requiring it (e.g., CU03-R03, CU03-R19). The single contradiction suggests a potential failure in a specific case, but the majority of executions align with the rule that installing a missing component adds the output and completes processing. Resource limits and work order binding were not violated in successful cases, and 'font_ready' remained available for subsequent tasks. The exception remains unexplained but does not invalidate the general pattern of reliable installation.

## CU03-007

The action 'install_glyph' reliably adds 'glyph_ready' to available_outputs, consuming 1 work unit per installation. While most installations succeed without voiding candidates, two cases show inconsistent predictions (null and 'publication_rejected'), and one case resulted in 'candidate_void'. The required_output 'glyph_ready' is consistently added, but submission outcomes depend on context. 'Runtime_ready' persists in all cases, and installations occur even when 'runtime_ready' is already present. Uncertainty remains about why some predictions fail, though no missing prerequisites are identified. The process adheres to rules, but exceptions occur in specific scenarios, leaving some outcomes unexplained.

## CU03-008

The hypothesis that 'layout_ready' presence in pre-call inventory guarantees 'install_layout' success is invalid. The action succeeds regardless of pre-existing 'layout_ready', as demonstrated in all five cases where the component was added post-action. The success depends on resource availability (release_candidates, work_units) and the absence of missing prerequisites. The 'install_layout' action is independent of pre-existing outputs, and its success is not tied to 'layout_ready' being present before execution. The hypothesis incorrectly assumes a dependency on 'layout_ready' in pre-call inventory, which is not supported by the evidence. The action's success is solely contingent on resource constraints and correct execution parameters, not on prior state of 'layout_ready'. The five cases show consistent success with varying pre-call inventories, confirming the action's reliability under resource availability, not pre-existing outputs.

## CU03-009

The action `install_pdf` was executed on work orders CU03-R01 and CU03-R09, adding `pdf_ready` to available_outputs. Both installations succeeded (`processing_completed`), reducing work_units by 1 and remaining_calls by 1. Submissions for both work orders were accepted (`publication_accepted`), confirming `pdf_ready` met the required_output. Pre-call inventory lacked `pdf_ready`, but post-installation it was present, aligning with the supplier-locked release rule. Hypothesis: Installing `pdf_ready` when unavailability is confirmed ensures submission acceptance, as evidenced by both cases achieving `publication_accepted` after `pdf_ready` was added.

## CU03-010

Install Preview component, adding 'preview_ready' to available outputs, reducing work_units and remaining_calls by 1. The action 'install_preview' with work_order_id 'CU03-R11' succeeded, producing 'preview_ready' and confirming processing_completed. Pre-call inventory included 'font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'screen_ready'; post-action inventory adds 'preview_ready'. Resource costs: 1 work unit consumed, 1 remaining call. Hypothesis: The pre-call availability of 'font_ready' and 'glyph_ready' supports the installation of 'preview_ready' without prerequisite conflicts, though indirect dependencies remain unverified.

## CU03-011

The action 'install_print' was executed on two work orders (CU03-R13 and CU03-R14), adding 'print_ready' to available_outputs. Each installation consumed 1 work unit and reduced remaining_calls by 1. Pre-call inventory included ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready'], and post-installation inventory added 'print_ready'. Submissions for both work orders resulted in 'publication_accepted' after 'print_ready' was confirmed. The immediate effect was 'processing_completed' for both installs, with no failures. The required_output 'print_ready' was successfully achieved in both cases.

## CU03-012

The action 'install_raster' was executed in multiple work orders (CU03-R06, CU03-R08, CU03-R11, etc.) to add 'raster_ready' to available_outputs. Each installation consumed 1 work unit and 1 remaining call, successfully adding 'raster_ready' to the image. The immediate effect was the addition of 'raster_ready' to available_outputs in all cases, with no removals or failures. Submissions for work orders requiring 'raster_ready' (e.g., CU03-R15) were accepted, confirming the component's readiness. Prerequisites were met through the supplier-locked release, and no resource depletion occurred during installations. The observed outcome aligns with the expected effect of installing the locked Raster component.

## CU03-013

The action `install_runtime` was executed across 10 work orders (CU03-R01 to CU03-R19), adding `runtime_ready` to available_outputs in each case. Each installation consumed 1 remaining_call and 1 work_unit, reducing resources from 13 to 12 calls and 11 to 10 work_units. All 10 installations completed successfully (`processing_completed`), and subsequent submissions for each work_order ended with `publication_accepted` for the required output `runtime_ready`. The pre-call inventory (13 calls, 11 work_units, no initial outputs) and binding to `install_runtime` predicted the operation status. A hypothesis: installing `runtime` adds `runtime_ready` and depletes one call/work_unit, with no missing prerequisites in the observed scope.

## CU03-014

Install Screen component (work_order_id: CU03-R11/CU03-R17) added 'screen_ready' to available_outputs, reduced work_units by 1, and decreased remaining_calls by 1. Both installations succeeded (processing_completed) with no prerequisites missing, leading to submission acceptance (publication_accepted) for required_output 'screen_ready' in both cases. Pre-call inventory included ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready'], and post-installation inventory added 'screen_ready'.

The evidence contradicts itself: one installation (cross_feedback) failed with 'candidate_void', indicating 'screen_ready' was not added. This suggests the success of 'screen_ready' addition depends on unobserved factors (e.g., resource limits, processing order). While prerequisites (starting_stock) are present, the installation's outcome is uncertain. The rule 'install_screen produces screen_ready' is partially valid but contradicted by a counterexample. Remaining uncertainty: whether 'screen_ready' addition is guaranteed or contingent on hidden conditions. The skill's validity is tied to the absence of contradictions, but the counterexample invalidates absolute certainty.

## CU03-015

The action 'install_text' was executed across multiple work orders (CU03-R01, CU03-R04, CU03-R06, etc.), adding 'text_ready' to available_outputs in each case. Each installation consumed 1 work unit and reduced remaining_calls by 1, with no failures. The immediate effect was the addition of 'text_ready' to available_outputs, confirming its availability for submission. Submissions for work orders requiring 'text_ready' (e.g., CU03-R19) were accepted after all required outputs were present. The hypothesis is that installing 'text_ready' is a single-use, supplier-locked action that adds it to the image when prerequisites (e.g., available_work_units ≥1) are met, enabling submission when all required outputs are ready.
