# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output not in before_outputs and starting_stock does not contain required_output, install_export produces export_ready, reduces work_units by 1, decreases remaining_calls by 1, and adds export_ready to available_outputs (evidence: CU01-005)
- When required_output not in before_outputs but starting_stock contains required_output, install_export results in candidate_void due to missing prerequisites (evidence: CU01-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between CU01-001 and CU01-005: install_export can both void and succeed when required_output is absent, depending on starting_stock.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and available_outputs does not contain 'font_ready' and work_units >= 1 and remaining_calls >= 1, add 'font_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and required_output is not already present in available_outputs, Add 'glyph_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU01-007)
- When available_outputs contains 'runtime_ready' and required_output is already present in available_outputs, No action required; 'glyph_ready' is not added (evidence: CU01-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between predicted 'publication_accepted' and observed 'processing_completed' in one case (CU01-R02).
- Uncertainty around the null prediction in one case (CU01-R02).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, add 'layout_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; enable submission when all required outputs are ready (evidence: CU01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' and 'pdf_ready' not in available_outputs, add 'pdf_ready' to available_outputs; work_units -= 1; remaining_calls -= 1 (evidence: CU01-009)
- When required_output != 'pdf_ready' or 'pdf_ready' in available_outputs, operation_status: candidate_void; work_order_ended = true; work_units -= 1; remaining_calls -= 1 (evidence: CU01-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between CU01-R01 and CU01-R09 for 'install_pdf' when required_output is 'pdf_ready' but available_outputs differ.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs and work_units >= 1, install_preview; add 'preview_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: CU01-010)
- When required_output != 'preview_ready' or 'preview_ready' in available_outputs or work_units < 1, invalid_action_format; no change to state (evidence: CU01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'glyph_ready', 'raster_ready', 'runtime_ready' and remaining_calls >= 10 and work_units >= 8, add 'print_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed'; if 'print_ready' is in available_outputs and remaining_calls <= 9, then submit_installation results in 'publication_accepted' (evidence: CU01-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'runtime_ready' and required_output is 'raster_ready', add 'raster_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and remaining_work_units >= 1 and remaining_calls >= 1, Add 'runtime_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; mark operation as processing_completed (evidence: CU01-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output not in available_outputs and work_units >= 1 and release_candidates >= 1, add 'screen_ready' to available_outputs; decrement work_units by 1, release_candidates by 1, and remaining_calls by 1 (evidence: CU01-014)
- When required_output not in available_outputs but missing_processing_prerequisite, candidate_void; no changes to state (evidence: CU01-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_screen' on work_order_id 'CU01-R18' (candidate_void vs processing_completed) when required_output is 'screen_ready' and available_outputs include 'glyph_ready', 'raster_ready', and 'runtime_ready'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs; consume 1 work unit; decrease remaining_calls by 1 (evidence: CU01-015)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in 6 cases where predictions diverged from expected outcomes for 'text_ready' installations (e.g., publication_accepted vs. processing_completed).
