# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains layout_ready or raster_ready and export_ready is not in available_outputs and work_units >= 1 and remaining_calls >= 1 and work_order_ended is false and candidate_voided is false, add export_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set work_order_ended to false if submission not yet triggered (evidence: CU06-006)
- When available_outputs does not contain layout_ready or raster_ready or export_ready is already present and work_order_ended is false and candidate_voided is false, set candidate_voided to true, decrement work_units by 1, decrement remaining_calls by 1, set work_order_ended to true (evidence: CU06-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for install_export (e.g., layout_ready vs. raster_ready) are not explicitly defined in the environment reference, leading to uncertainty in distinguishing direct dependencies from incidental stock. Both buckets indicate missing prerequisites caused voiding, but the specific required components remain ambiguous.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain font_ready and work_order_ended is false and work_units >= 1, font_ready is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and does not contain 'glyph_ready', adds 'glyph_ready' to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: CU06-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' && 'layout_ready' not in available_outputs, add 'layout_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU06-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains layout_ready, Adds pdf_ready to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to processing_completed (evidence: CU06-010)
- When available_outputs does not contain layout_ready, Marks work_order_ended as true, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to candidate_void (evidence: CU06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains screen_ready and preview_ready is not in available_outputs, preview_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, and work_order_ended remains false (evidence: CU06-011)
- When available_outputs does not contain screen_ready or preview_ready is already present, candidate_voided is set to true, work_order_ended becomes true, work_units decreases by 1, and remaining_calls decreases by 1 (evidence: CU06-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' && 'layout_ready' in available_outputs, add 'print_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; work_order_ended = false; candidate_voided = false (evidence: CU06-012)
- When required_output != 'print_ready' || 'layout_ready' not in available_outputs, set candidate_voided = true; decrement work_units by 1; decrement remaining_calls by 1; work_order_ended = true (evidence: CU06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains layout_ready and raster_ready is not in available_outputs, adds raster_ready to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: CU06-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs == [] && required_output != runtime_ready, available_outputs becomes [runtime_ready], remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU06-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'runtime_ready' and work_units ≥ 1, Adds 'screen_ready' to available_outputs, decrements remaining_calls and work_units by 1 (evidence: CU06-015)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'runtime_ready' is a prerequisite for 'install_screen' due to inconsistent 'starting_stock' reports (e.g., CU06-R11 claimed no ready outputs but had 'runtime_ready' in state). The rule assumes 'runtime_ready' is present based on pre-action states, but this may not align with all 'starting_stock' descriptions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not include text_ready, Adds text_ready to available_outputs, decrements remaining_calls and work_units by 1, and results in processing_completed. (evidence: CU06-016)

The effect is unknown when no single branch applies.
