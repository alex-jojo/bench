# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' and 'export_ready' not in available_outputs and 'font_ready' in available_outputs and 'runtime_ready' in available_outputs, install_export produces 'export_ready', reduces work_units by 1, remaining_calls by 1, and adds 'export_ready' to available_outputs (evidence: CU07-006)
- When required_output == 'export_ready' and 'export_ready' not in available_outputs and ('font_ready' not in available_outputs or 'runtime_ready' not in available_outputs), install_export results in 'candidate_void' due to missing prerequisites, reduces work_units by 1, remaining_calls by 1, and ends the work order (evidence: CU07-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'install_export' are not fully resolved due to conflicting evidence. The presence of 'font_ready' and 'runtime_ready' in available_outputs correlates with success in one case and failure in another, but the definitive condition remains uncertain.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs and 'runtime_ready' in available_outputs, add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: CU07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'runtime_ready' in available_outputs and action == 'install_glyph', add 'glyph_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: CU07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready' and work_units >= 1, add 'layout_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, and text_ready, add pdf_ready to available_outputs; decrement work_units by 1, remaining_calls by 1; mark work_order_ended as false, candidate_voided as false (evidence: CU07-010)
- When available_outputs lacks any of font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, or text_ready, mark candidate_voided as true, work_order_ended as true; decrement work_units by 1, remaining_calls by 1; no change to available_outputs (evidence: CU07-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'layout_ready' and 'screen_ready', install_preview produces 'preview_ready' with work_units cost 1, remaining_calls decreases by 1, available_outputs adds 'preview_ready' (evidence: CU07-003, CU07-011)
- When available_outputs does not contain 'layout_ready' or 'screen_ready', install_preview results in candidate_void status with work_units and remaining_calls decreased by 1, no changes to available_outputs (evidence: CU07-003, CU07-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include 'print_ready' and required_output is 'print_ready', install_print is attempted, consuming 1 work_unit and 1 remaining_call. The action results in 'processing_completed' if prerequisites are met, otherwise 'candidate_void'. (evidence: CU07-012)
- When available_outputs does not include 'print_ready' but other prerequisites are missing, install_print results in 'candidate_void' due to missing prerequisites, consuming 1 work_unit and 1 remaining_call. (evidence: CU07-004)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'install_print' are not fully resolved due to conflicting outcomes in different contexts. The presence of other components (e.g., 'layout_ready', 'raster_ready') may influence the outcome, but this is not explicitly documented in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'] and remaining_calls > 0 and work_units > 0, add 'raster_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU07-013)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about prerequisites in cases where 'processing_completed' predictions differ despite identical inputs (e.g., null or 'publication_accepted' outcomes).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output == 'runtime_ready' && available_outputs does not contain 'runtime_ready' && work_units >= 1 && remaining_calls >= 1, add 'runtime_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1 (evidence: CU07-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'layout_ready' and 'text_ready' and required_output is 'screen_ready', add 'screen_ready' to available_outputs, consume 1 work_unit, reduce remaining_calls by 1, set operation_status to processing_completed (evidence: CU07-015)
- When available_outputs does not contain 'layout_ready' or 'text_ready' and required_output is 'screen_ready', set operation_status to candidate_void, reduce remaining_calls by 1, consume 1 work_unit (evidence: CU07-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'runtime_ready' in available_outputs and work_units > 0 and remaining_calls > 0, execute install_text with work_order_id, adding 'text_ready' to available_outputs, reducing work_units by 1 and remaining_calls by 1, with operation_status 'processing_completed' (evidence: CU07-016)

The effect is unknown when no single branch applies.
