# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready' and required_output is 'export_ready', operation_status becomes candidate_void; work_units decreases by 1; remaining_calls decreases by 1; candidate_voided is set to true; work_order_ended remains false (evidence: CU01-001)
- When available_outputs contains 'export_ready' and required_output is 'export_ready', operation_status becomes processing_completed; work_units decreases by 1; remaining_calls decreases by 1; 'export_ready' is added to available_outputs (evidence: CU01-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and required_output is 'font_ready', add 'font_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: CU01-006)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about exceptions where 'candidate_void' might affect outcomes, but no clear pattern was identified in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs, add 'glyph_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, and text_ready, produce layout_ready, reduce remaining_calls by 1, reduce work_units by 1 (evidence: CU01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'font_ready', 'glyph_ready', 'layout_ready', 'text_ready', and 'runtime_ready' and remaining_calls > 0 and work_units > 0, install_pdf produces 'pdf_ready' and consumes 1 work unit, decreases remaining_calls by 1, and adds 'pdf_ready' to available_outputs (evidence: CU01-009)
- When available_outputs lacks any of 'font_ready', 'glyph_ready', 'layout_ready', 'text_ready', or 'runtime_ready' and remaining_calls > 0 and work_units > 0, install_pdf results in 'candidate_void' (failure), consumes 1 work unit, decreases remaining_calls by 1, and leaves available_outputs unchanged (evidence: CU01-002)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisite dependencies for install_pdf remain uncertain due to conflicting evidence. While 'font_ready', 'glyph_ready', 'layout_ready', 'text_ready', and 'runtime_ready' are consistently present in successful cases (S5, S6), failed cases (S1-S4) show partial presence without clear patterns. Additional factors may influence outcomes, but no definitive evidence identifies them.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains font_ready and glyph_ready and runtime_ready and screen_ready and text_ready, add preview_ready to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: CU01-010)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of screen_ready as a prerequisite for install_preview is inferred from the successful case (CU01-R11) where it was present, while failed cases (CU01-R06, CU01-R08, CU01-R12) lacked it. However, the exact dependency chain (e.g., whether screen_ready is a direct prerequisite or an indirect ancestor) remains unresolved due to conflicting evidence in the buckets.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs and 'glyph_ready' in available_outputs and 'raster_ready' in available_outputs and 'runtime_ready' in available_outputs, install_print with work_order_id 'CU01-R13' adds 'print_ready' to available_outputs, consumes 1 work_unit and 1 remaining_call (evidence: CU01-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain 'raster_ready' and work_units > 0 and remaining_calls > 0, add 'raster_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and work_units ≥ 1 and remaining_calls ≥ 1, operation_status becomes processing_completed, add runtime_ready to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU01-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready and glyph_ready and runtime_ready and text_ready, add screen_ready to available_outputs (evidence: CU01-014)
- When available_outputs does not contain font_ready or text_ready, result in candidate_void status (evidence: CU01-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not contain 'text_ready' and work_units >= 1 and remaining_calls >= 1, add 'text_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU01-015)

The effect is unknown when no single branch applies.
