# L1 Skill Library

## CU11-001

The action 'install_export' failed in both cases (CU11-R02 and CU11-R08) due to a missing prerequisite: 'export_ready' was not present in the starting stock. Pre-call inventory for CU11-R02 included ['font_ready', 'glyph_ready', 'runtime_ready'], while for CU11-R08 it included ['font_ready', 'glyph_ready', 'layout_ready', 'raster_ready', 'runtime_ready', 'text_ready']. The required output 'export_ready' was absent, causing the installation to void (candidate_void) as the supplier-locked Export component could not be installed without its prerequisite. The failure was confirmed by the 'missing_processing_prerequisite' feedback, with no outputs added or removed. A testable hypothesis: if 'export_ready' is present in starting_stock, the installation would succeed.

## CU11-002

The action 'install_pdf' on work order CU11-R04 failed with 'candidate_void' due to missing prerequisites. Pre-call inventory lacked 'pdf_ready' (required output), while 'runtime_ready' and other outputs were present. The failure was confirmed by feedback indicating 'missing_processing_prerequisite', as the installation tool could not complete the task without the required component. This aligns with the rule that installing a missing component voids the image. The immediate effect was setting 'candidate_voided' to true and decrementing work units and remaining calls. The required output 'pdf_ready' was not available in the pre-call state, which is the sole reason for the failure.

## CU11-003

The install_preview action on work orders CU11-R12 and CU11-R16 failed with candidate_void due to missing prerequisites. Before the call, available_outputs lacked preview_ready (required_output for CU11-R12) and raster_ready (required_output for CU11-R16). Both cases had runtime_ready in starting_stock but no other installed components. The failure reason was 'missing_processing_prerequisite', indicating the absence of the target output (preview_ready/raster_ready) as a prerequisite for installation. The system voided the action because the required output was not already present, despite the component being uninstalled. Hypothesis: The prerequisite for install_preview is the presence of the target output (preview_ready), which must be explicitly confirmed before installation, even if the component is not yet installed.

## CU11-004

The action 'install_print' with work_order_id 'CU11-R06' failed as a 'candidate_void' due to a missing prerequisite. Pre-call available_outputs lacked 'print_ready' (present: ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready']), and the required_output 'print_ready' was not in the starting_stock. This voided the installation attempt, leaving no outputs modified, with work_units reduced by 1 and remaining_calls decreased by 1. The failure aligns with the recorded reason 'missing_processing_prerequisite', indicating 'print_ready' was absent before the install action. Hypothesis: Without 'print_ready' in available_outputs, 'install_print' cannot proceed, as evidenced by the voided status in both cases.

## CU11-005

The action 'install_screen' with work_order_id 'CU11-R18' failed as 'candidate_void' due to missing prerequisites. Before the call, available_outputs were ['font_ready', 'glyph_ready', 'runtime_ready'], and 'screen_ready' was not added. Resource costs decreased by 1 work_unit and 1 remaining_call. The failure reason 'missing_processing_prerequisite' indicates that 'screen_ready' could not be installed without its required dependencies (e.g., 'font_ready', 'glyph_ready', or others not present). Hypothesis: The missing prerequisite is the absence of critical dependencies for 'screen_ready' installation, as no other outputs were available to satisfy the locked component's requirements.

## CU11-006

Install Export component to add 'export_ready' output, reducing remaining_calls and work_units by 1. The action succeeded, adding 'export_ready' to available_outputs while preserving other pre-call outputs like 'font_ready' and 'runtime_ready'. Submission later accepted the deliverable, confirming 'export_ready' met the required_output. Prerequisite 'export_ready' was absent before installation, and no resource depletion occurred. Hypothesis: Pre-call inventory with 'font_ready' and 'runtime_ready' allowed independent installation of 'export_ready' without conflicts.

## CU11-007

The 'install_font' action was successfully executed across multiple work orders (CU11-R01 to CU11-R20), adding 'font_ready' to available_outputs in each case. This action reduced remaining_calls and work_units by 1 per invocation, with 16 out of 19 cases resulting in 'processing_completed' status. Submissions for work orders requiring 'font_ready' (e.g., CU11-R03, CU11-R07) were accepted after installing the component, confirming 'font_ready' as a critical prerequisite for task completion. The consistent success of 'install_font' highlights its role in enabling downstream outputs like 'preview_ready' and 'text_ready' in subsequent work orders.

## CU11-008

The action 'install_glyph' was executed across 20 work orders (CU11-R01 to CU11-R20), each adding 'glyph_ready' to available_outputs while decrementing work_units by 1 and remaining_calls by 1. All 20 installations resulted in 'processing_completed' with no voids, confirming 'glyph_ready' was successfully installed in every case. The required_output varied per work_order (e.g., 'export_ready', 'font_ready'), but 'glyph_ready' was consistently added as a component. Resource consumption (work_units: 10→9, remaining_calls: 13→11) and output addition (glyph_ready) were recorded for each case. Submissions for 10 work_orders (CU11-R01, CU11-R03, etc.) were accepted, indicating 'glyph_ready' met prerequisites for deliverables.

## CU11-009

The action 'install_layout' was executed for work_order_id 'CU11-R01', adding 'layout_ready' to available_outputs. This reduced remaining_calls from 10 to 9 and work_units from 8 to 7. The submission for this work_order was accepted (publication_accepted) after all required outputs (export_ready, font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready) were present. The immediate effect confirmed 'layout_ready' as added, with no removals. The hypothesis is that installing 'layout_ready' satisfies the target when it is the required_output, and submission is accepted if all components in the required_output list are present in available_outputs.

## CU11-010

install_pdf

## CU11-011

The action 'install_preview' with work_order_id 'CU11-R11' added 'preview_ready' to available_outputs, reducing remaining_calls from 7 to 6 and work_units from 5 to 4. The install completed successfully (operation_status: processing_completed), confirming the presence of 'preview_ready' in the image. Pre-call inventory included ['font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', 'runtime_ready', 'screen_ready'], and post-installation outputs now include 'preview_ready'. Submission later resulted in publication_accepted, but the immediate effect of the install was confirmed without failure or resource depletion.

## CU11-012

The action 'install_print' with work_order_id 'CU11-R13' added 'print_ready' to available_outputs, reducing remaining_calls from 8 to 7 and work_units from 6 to 5. The case_outcomes confirm submission acceptance (publication_accepted) after the installation, with no prerequisites missing. The hypothesis is that the pre-call inventory (available_outputs: font_ready, glyph_ready, raster_ready, runtime_ready, text_ready) and the install_print action directly caused the 'print_ready' addition, validated by the state_diff and feedback scores. Missing inputs are unknown, but the required_output 'print_ready' was successfully achieved.

## CU11-013

install_raster was executed for work_order_ids CU11-R08, CU11-R13, CU11-R15, and CU11-R16, adding 'raster_ready' to available_outputs in all cases. Each call reduced remaining_calls by 1 (from 9→8) and work_units by 1 (7→6). The action succeeded with 'processing_completed' status in all instances, confirming the component's availability. Required_output 'raster_ready' was explicitly targeted in two cases (CU11-R15, CU11-R16), while other cases (CU11-R08, CU11-R13) had unrelated targets. The pre-call inventory in all cases included 'font_ready', 'glyph_ready', and 'runtime_ready', with 'raster_ready' absent before installation. A hypothesis: the presence of 'runtime_ready' in starting_stock and sufficient work_units (≥7) enabled successful installation, aligning with the 0.75–0.83 process scores.

## CU11-014

install_runtime was executed across 10 distinct work orders (CU11-R01 to CU11-R19), each adding 'runtime_ready' to available_outputs and decrementing work_units by 1 (from 11 → 10) and remaining_calls by 1 (13 → 12). All 10 installations succeeded with 'processing_completed' status, and submissions for each work order were accepted (publication_accepted). The action's immediate effect was consistent: 'runtime_ready' was added to available_outputs in all cases, with no missing prerequisites or failures. A testable hypothesis is that 'runtime_ready' is a required dependency for all 10 work orders, as its presence was confirmed in all post-installation states.

## CU11-015

Install Screen component on work order CU11-R11 and CU11-R17, adding 'screen_ready' to available_outputs. The action consumed 1 work unit and 1 remaining call, resulting in 'processing_completed' status. Both work orders subsequently submitted successfully with 'publication_accepted' outcomes. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', and 'pdf_ready'; 'screen_ready' was newly added. No prerequisites were missing, and no resources were depleted during installation.

## CU11-016

The action 'install_text' was executed for work orders CU11-R04, CU11-R06, CU11-R08, CU11-R12, CU11-R13, CU11-R14, CU11-R15, CU11-R16, CU11-R19, and CU11-R20. Each call added 'text_ready' to available_outputs, reduced remaining_calls by 1, and consumed 1 work_unit. The immediate effect was 'processing_completed' with 'text_ready' added in all cases. Submissions for work orders requiring 'text_ready' (CU11-R19, CU11-R15, CU11-R13) were accepted, but the core action's success depended on the absence of 'text_ready' in starting_stock. The hypothesis is: installing 'text_ready' is valid when required_output is 'text_ready' and starting_stock lacks it, with no prerequisite conflicts.
