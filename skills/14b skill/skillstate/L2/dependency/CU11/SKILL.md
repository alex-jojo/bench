# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' && !available_outputs.includes('export_ready'), available_outputs adds 'export_ready'; operation_status is 'processing_completed'; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false (evidence: CU11-006)
- When required_output != 'export_ready', operation_status is 'candidate_void'; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended becomes true (evidence: CU11-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains glyph_ready and runtime_ready and required_output == font_ready, add font_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and work_units >= 1, available_outputs adds 'glyph_ready', work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains font_ready, glyph_ready, and runtime_ready, Adds layout_ready to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: CU11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready' and 'runtime_ready' and 'font_ready' and 'glyph_ready', add 'pdf_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and mark operation as processing_completed (evidence: CU11-010)
- When available_outputs lacks 'layout_ready' or 'runtime_ready' or 'font_ready' or 'glyph_ready', mark operation as candidate_void, end work_order, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU11-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' && 'preview_ready' not in available_outputs, available_outputs adds 'preview_ready'; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false; candidate_voided remains false (evidence: CU11-011)
- When required_output != 'preview_ready', candidate_voided becomes true; work_order_ended becomes true; work_units decreases by 1; remaining_calls decreases by 1 (evidence: CU11-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready' and required_output == 'print_ready', add 'print_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set work_order_ended to false (evidence: CU11-012)
- When available_outputs does not contain 'raster_ready' and required_output == 'print_ready', set candidate_voided to true, set work_order_ended to true, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU11-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other dependencies (e.g., font_ready or text_ready) might also be involved in print installation, though evidence directly supports raster_ready as the critical prerequisite.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not include 'raster_ready' and work_order_ended is false and candidate_voided is false and remaining_calls > 0 and work_units > 0, add 'raster_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to processing_completed (evidence: CU11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs == [] && required_output != 'runtime_ready', available_outputs becomes ['runtime_ready'], remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'layout_ready' and 'pdf_ready', add 'screen_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU11-015)
- When available_outputs does not contain 'layout_ready' or 'pdf_ready', set candidate_voided to true, end work_order, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU11-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs contains 'runtime_ready' and available_outputs does not contain 'text_ready', available_outputs adds 'text_ready', remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU11-016)

The effect is unknown when no single branch applies.
