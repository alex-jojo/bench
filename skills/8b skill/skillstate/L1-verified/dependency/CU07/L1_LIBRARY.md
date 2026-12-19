# L1 Skill Library

## CU07-001

The action 'install_export' was executed on work_order_id 'CU07-R02', resulting in a 'candidate_void' status due to a missing prerequisite. The pre-call inventory lacked 'export_ready', and the available outputs were ['font_ready', 'glyph_ready', 'runtime_ready', 'text_ready']. The operation consumed 1 work unit and reduced remaining calls by 1, ending the work order with 'candidate_voided' and 'work_order_ended' flags set. The failure reason was 'missing_processing_prerequisite', confirmed by the terminal outcome. No outputs were added, and the state transitioned from processing_completed to candidate_void.

## CU07-002

The install_pdf action failed across multiple work orders (CU07-R04, CU07-R10, CU07-R16) due to a missing_processing_prerequisite, resulting in a candidate_void status. The immediate effect included decrementing remaining_calls by 1, work_units by 1, and marking the work_order_ended and candidate_voided flags. The available_outputs before the call contained runtime_ready but lacked other required dependencies for successful PDF installation, as evidenced by the irreversibly failed processing outcomes.

## CU07-003

install_preview with work_order_id CU07-R06 failed due to missing prerequisite layout_ready. The action attempted to install Preview but resulted in candidate_void status. Pre-call available_outputs included font_ready, glyph_ready, runtime_ready, text_ready (missing layout_ready). Work_units and remaining_calls decreased by 1 each. The required_output preview_ready was not produced as the prerequisite layout_ready was absent, leading to irreversible_failure. This aligns with the observed operation_status: candidate_void. Hypothesis: The absence of layout_ready in the pre-call inventory directly caused the failed installation of Preview, as the system requires all dependencies to be present before proceeding with the installation.

## CU07-004

The action 'install_print' with work_order_id 'CU07-R14' resulted in a 'candidate_void' status due to a missing prerequisite 'print_ready'. The pre-call inventory lacked 'print_ready' despite having 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready'. The state transitioned to 'work_order_ended':true, 'candidate_voided':true, with work_units reduced by 1 and remaining_calls decreased by 1. The failure was attributed to 'missing_processing_prerequisite', confirming the necessity of 'print_ready' for successful installation. Hypothesis: The absence of 'print_ready' in the pre-call inventory directly caused the candidate_void status, as evidenced by the unchanged available_outputs and irreversible_failure flag.

## CU07-005

The 'install_screen' action's success depends on the presence of 'layout_ready' and 'text_ready' in available_outputs. The original failure (candidate_void) occurred due to their absence, while the counterexample succeeded with their inclusion. The 'missing_processing_prerequisite' error is ambiguous but aligns with the absence of these components. Pre-call conditions must verify both are present to avoid failure. The exact missing component remains unspecified, but the presence of 'layout_ready' and 'text_ready' is critical for successful installation.

## CU07-006

The action 'install_export' with work_order_id 'CU07-R01' successfully added 'export_ready' to available_outputs, reducing remaining_calls by 1 and work_units by 1. Pre-call inventory included 'font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', 'raster_ready', 'runtime_ready', and 'text_ready'. The operation_status is 'processing_completed', confirming the Export component installation without prerequisites or resource depletion.

## CU07-007

The action 'install_font' with argument 'work_order_id' successfully installs the Font component, producing 'font_ready' and consuming one work unit and one remaining call. The immediate effect is 'processing_completed', adding 'font_ready' to available_outputs while reducing work_units and remaining_calls by 1. This outcome is consistently observed across multiple cases, confirming the Font installation's validity and resource impact.

## CU07-008

The action 'install_glyph' was executed with work_order_id 'CU07-R01', adding 'glyph_ready' to available_outputs. This consumed 1 remaining_call and 1 work_unit, transitioning the state from ['runtime_ready'] to ['glyph_ready', 'runtime_ready']. The operation_status was 'processing_completed', confirming successful installation without prerequisite failures. The action's product 'glyph_ready' directly addresses the target output, leveraging the pre-existing 'runtime_ready' from starting_stock. No resource depletion or invalid operations were recorded, aligning with the tool's single-use constraint.

## CU07-009

The action 'install_layout' with work_order_id 'CU07-R01' added 'layout_ready' to available_outputs, consuming 1 call and 1 work unit. Pre-call inventory included ['font_ready','glyph_ready','runtime_ready','text_ready'], confirming Layout installation succeeded without prerequisites. Hypothesis: Layout installation succeeds when 'layout_ready' is not already present and work_units ≥1, as evidenced by 11/11 cases showing 'processing_completed' with added 'layout_ready' and work_unit deltas.

## CU07-010

install_pdf with work_order_id CU07-R01 and CU07-R09

Action: install_pdf
Arguments: {"work_order_id":"CU07-R01"}, {"work_order_id":"CU07-R09"}
Immediate Effect: processing_completed
Added Outputs: ["pdf_ready"]
Removed Outputs: []
Resource Changes: work_units -1, remaining_calls -1
Pre-call Inventory: CU07-R01 had ["font_ready","glyph_ready","layout_ready","raster_ready","runtime_ready","text_ready"], CU07-R09 had ["font_ready","glyph_ready","layout_ready","raster_ready","runtime_ready","text_ready"]

Hypothesis: Installing PDF (install_pdf) successfully adds "pdf_ready" to available_outputs when executed on work_orders with valid starting_stock and sufficient work_units, regardless of initial component presence. The operation consumes 1 work_unit and 1 remaining_call, with no irreversible failure observed in both cases.

## CU07-011

The action 'install_preview' requires 'screen_ready' as a prerequisite, confirmed by counterexamples where its absence caused 'candidate_void' status. Pre-call inventory must include 'screen_ready' and other components like 'font_ready','glyph_ready','layout_ready','runtime_ready','text_ready' to avoid errors. Work unit consumption aligns with 1 unit when prerequisites are met, but deviations (e.g., 3 units in a counterexample) indicate missing dependencies. Hypothesis: 'screen_ready' is necessary, while other components are present in examples. Uncertainty remains about exact dependency thresholds and error-specific unit costs. Status names: 'processing_completed' (success), 'candidate_void' (failure). No inferred inverse conditions or hidden exceptions.

## CU07-012

install_print can be installed when print_ready is not in available_outputs, consuming 1 work_unit and 1 remaining_call. The operation_status 'processing_completed' confirms success in some cases, while 'candidate_void' indicates uncertainty due to unobserved dependencies. Testable pre-call condition: print_ready must not be in available_outputs. Status names: 'processing_completed' (success), 'candidate_void' (uncertain). Direct dependencies remain unobserved due to limited evidence and conflicting cross_feedback examples.

## CU07-013

The action 'install_raster' produces 'raster_ready' when executed on a work_order with available_outputs containing ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'], consuming 1 work unit and 1 call. This is confirmed by the first in_bucket example where 'processing_completed' prediction matches expected outcome. However, other cases show inconsistent predictions (null or 'publication_accepted') despite identical inputs, indicating uncertainty about prerequisites. The direct dependency is clear: 'install_raster' generates 'raster_ready' when starting_stock includes the required components. The contradiction arises from unobserved factors in other cases, leaving their prerequisites unresolved. Resource limits and work order binding are not explicitly linked to failure in these examples. The skill remains valid for the observed case but cannot be generalized without additional data.

## CU07-014

The action 'install_runtime' with argument {"work_order_id":"CU07-R03"} added 'runtime_ready' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. This operation was successfully processed (processing_completed) and later submitted (publication_accepted) for work_order_id CU07-R03, confirming 'runtime_ready' as a valid output. Hypothesis: Installing Runtime completes processing, adding 'runtime_ready' and consuming resources, which enables submission when required outputs are met. Pre-call inventory (empty available_outputs, 11 work units, 13 calls) predicts this outcome.

## CU07-015

The action 'install_screen' was executed with work_order_id 'CU07-R08', adding 'screen_ready' to available_outputs. This consumed 1 work_unit and reduced remaining_calls by 1, resulting in processing_completed status. The pre-call available_outputs included ['font_ready','glyph_ready','layout_ready','runtime_ready','text_ready'], and post-installation, 'screen_ready' was added without removals. Resource costs were applied as per the tool's specifications, with no irreversible failures recorded.

## CU07-016

The action 'install_text' was executed with work_order_id 'CU07-R01', adding 'text_ready' to available_outputs. This reduced work_units by 1 (from 9 to 8) and remaining_calls by 1 (from 11 to 10). The operation_status is processing_completed, confirming successful installation of the Text component without prerequisites or failures. The output 'text_ready' is now available, and resource costs are accounted for in the state_diff.
