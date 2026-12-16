# L1 Skill Library

## CU11-001

The action 'install_export' on work_order_id 'CU11-R02' failed with 'candidate_void' status due to a missing_processing_prerequisite. Pre-call inventory showed 'available_outputs' contained ['font_ready', 'glyph_ready', 'runtime_ready'], but 'export_ready' was absent. This absence invalidated the installation, reducing 'work_units' by 1 and 'remaining_calls' by 1, while marking 'work_order_ended' and 'candidate_voided' as true. The hypothesis is that the absence of 'export_ready' in the pre-call inventory directly caused the failure, as the tool requires it as a prerequisite. This aligns with the observed 'candidate_void' outcome and the irreversible failure flag.

## CU11-002

install_pdf failed due to missing prerequisites in both cases. The action 'install_pdf' was executed on work orders CU11-R04 and CU11-R10, resulting in 'candidate_void' status with 'missing_processing_prerequisite' as the recorded reason. Pre-call available_outputs for CU11-R04 included ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready'], while CU11-R10 had ['font_ready', 'glyph_ready', 'runtime_ready']. Neither inventory contained the required dependencies for PDF installation, leading to irreversible failure. The hypothesis is that the absence of prerequisite components (e.g., 'pdf_ready' or indirect dependencies) caused the void status, as both cases lacked the necessary inventory to satisfy the installation's requirements.

## CU11-003

The action 'install_preview' was executed with work_order_id 'CU11-R12', but failed with status 'candidate_void' due to a missing_processing_prerequisite. Pre-call inventory showed 'preview_ready' was absent from available_outputs, which included ['font_ready','glyph_ready','runtime_ready','text_ready']. This absence invalidated the installation, reducing work_units by 1 and remaining_calls by 1, while marking the work_order as ended. The hypothesis is that the prerequisite 'preview_ready' was missing, as confirmed by the pre-call state and feedback.

## CU11-004

The action 'install_print' was executed on work_order_id 'CU11-004', resulting in a 'candidate_void' status due to a missing_processing_prerequisite. The pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready', but 'print_ready' was absent. The operation consumed 1 work_unit and reduced remaining_calls by 1, ending the work_order_ended. The failure indicates a prerequisite (likely 'print_ready') was missing, as the available_outputs did not include it. Hypothesis: The action failed because 'print_ready' was not installed before attempting 'install_print', as it was not present in the starting_stock or previously installed components.

## CU11-005

install_screen with work_order_id CU11-R18 failed due to missing_processing_prerequisite. The pre-call inventory lacked required dependencies for screen installation, resulting in candidate_void status. Available outputs were ['font_ready', 'glyph_ready', 'runtime_ready'], but 'screen_ready' was not present. This absence triggered irreversible failure, reducing work_units by 1 and remaining_calls by 1. The hypothesis links the missing 'screen_ready' prerequisite to the candidate_void outcome, as no earlier installation of screen or its dependencies was recorded in the available_outputs or starting_stock.

## CU11-006

install_export with work_order_id CU11-R01 processed successfully, adding export_ready to available_outputs. Resource costs: 1 remaining_call and 1 work_unit deducted. Pre-call inventory included font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready. Post-call inventory includes export_ready and the same components. Submission tool submit_installation accepted the deliverable with publication_accepted status. Hypothesis: The presence of font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready in pre-call inventory, combined with the installation of export_ready, predicts the processing_completed status and subsequent publication_accepted outcome for the required_output export_ready.

## CU11-007

The action 'install_font' was executed across multiple work orders (CU11-R01 to CU11-R20), adding 'font_ready' to available_outputs in all cases. Pre-call inventory consistently included ['glyph_ready', 'runtime_ready'], with no prior 'font_ready'. The operation consumed 1 work unit and 1 remaining call per execution, producing 'font_ready' as the sole output. Success relied on absence of prerequisite conflicts and sufficient resources, as evidenced by unchanged candidate_voided status and irreversible_failure=false in all cases. The hypothesis is that 'font_ready' installation succeeded due to unlocked component availability and correct inventory state, with no overlapping dependencies or resource depletion.

## CU11-008

install_glyph with work_order_id CU11-008 successfully added 'glyph_ready' to available_outputs, consumed 1 work unit and 1 remaining call. Pre-call inventory included 'runtime_ready' (from starting_stock or prior installations). The operation_status was 'processing_completed' with no irreversible failure, confirming glyph installation as a valid action under the given resource constraints and available_outputs state.

## CU11-009

The action 'install_layout' with work_order_id 'CU11-009' executed successfully, adding 'layout_ready' to available_outputs. The operation consumed 1 remaining_call and 1 work_unit, transitioning the state from ['font_ready','glyph_ready','runtime_ready'] to ['font_ready','glyph_ready','layout_ready','runtime_ready']. This aligns with the processing_completed status, confirming the locked Layout component installation without prerequisite conflicts or resource depletion.

## CU11-010

The action 'install_pdf' was executed, adding 'pdf_ready' to available_outputs and consuming 1 work unit and 1 remaining call. The operation status was 'processing_completed', and subsequent submission via 'submit_installation' resulted in 'publication_accepted' for the PDF target. Pre-call available_outputs included ['font_ready','glyph_ready','layout_ready','runtime_ready'], with work_units and remaining_calls reduced by 1 post-action.

## CU11-011

The action 'install_preview' with argument binding 'work_order_id': 'CU11-R11' added 'preview_ready' to available_outputs, consumed 1 work unit and 1 remaining call. The operation status is 'processing_completed', with no removed outputs. Pre-call inventory included ['font_ready','glyph_ready','layout_ready','pdf_ready','runtime_ready','screen_ready'], and post-call inventory includes the added 'preview_ready'. Resource costs were applied as per the locked component installation rules.

## CU11-012

The action 'install_print' with work_order_id 'CU11-R13' successfully added 'print_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation status is 'processing_completed', confirming the Print component installation without prerequisites or failures. The pre-call inventory lacked 'print_ready', and the post-call state includes it alongside existing outputs like 'font_ready' and 'glyph_ready'.

## CU11-013

The action 'install_raster' with work_order_id 'CU11-013' successfully added 'raster_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1. Pre-call inventory lacked 'raster_ready', confirming the installation was necessary. The operation status was 'processing_completed', with no prior presence of the output in available_outputs. Resource costs were applied as per rules, and the output was confirmed in post-state snapshots across multiple cases.

## CU11-014

The action 'install_runtime' with work_order_id 'CU11-014' successfully added 'runtime_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. This installation completed processing without failure, aligning with the observed state_diff and operation_status 'processing_completed' in the immediate_effect.

## CU11-015

The action 'install_screen' with work_order_id 'CU11-R11' successfully added 'screen_ready' to available_outputs, consuming 1 work unit and 1 remaining call. Pre-call inventory lacked 'screen_ready', confirming it as a missing prerequisite. The operation_status 'processing_completed' indicates the installation tool completed its task without irreversible failure, aligning with the post-call state showing 'screen_ready' in available_outputs. This outcome is consistent across both cases (CU11-R11 and CU11-R17), where the same action produced identical effects. The hypothesis is that the pre-call absence of 'screen_ready' and the tool's execution directly caused its addition, with resource costs predictable from the state_diff. Submission later accepted the deliverable, but the immediate effect focuses on the installation's completion.

## CU11-016

install_text with work_order_id CU11-R04 executed successfully, adding text_ready to available_outputs and consuming 1 remaining_call and 1 work_unit. The operation_status is processing_completed, confirming text_ready as a new output without prerequisites or conflicts.
