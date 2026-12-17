# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready' and required_output == 'export_ready', install_export produces 'export_ready', consumes 1 work unit, reduces remaining_calls by 1, and adds 'export_ready' to available_outputs (evidence: CU10-006)
- When available_outputs contains 'export_ready' or prerequisites for 'export_ready' are missing, install_export fails with status 'candidate_void', consumes 1 work unit, reduces remaining_calls by 1, and does not add 'export_ready' to available_outputs (evidence: CU10-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'export_ready' installation are not explicitly defined in the training data, leading to ambiguity in determining failure conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: CU10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs and work_units > 0, add 'glyph_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, mark operation as processing_completed (evidence: CU10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs and 'runtime_ready' in available_outputs, install_layout with work_order_id == opening.initial.work_order_id, adding 'layout_ready' to available_outputs, decrementing remaining_calls by 1 and work_units by 1 (evidence: CU10-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'raster_ready' and 'runtime_ready' and 'font_ready' and 'text_ready' and 'glyph_ready', add 'pdf_ready' to available_outputs and consume 1 work_unit and 1 remaining_call (evidence: CU10-010)
- When available_outputs does not contain 'raster_ready' or 'runtime_ready' or 'font_ready' or 'text_ready' or 'glyph_ready', result in 'candidate_void' with no changes to available_outputs and consume 1 work_unit and 1 remaining_call (evidence: CU10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs does not contain 'preview_ready' and work_units > 0, add 'preview_ready' to available_outputs, consume 1 work unit, set operation_status to 'processing_completed' (evidence: CU10-011)
- When available_outputs contains 'preview_ready' or work_units <= 0, operation_status remains unchanged, no changes to available_outputs (evidence: CU10-003)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'layout_ready' in pre-call inventory (S1 and S3) does not consistently determine the outcome of 'install_preview'. While S3 (O3) succeeded with 'layout_ready' present, S1 (O1) failed despite 'layout_ready' being present. This suggests that 'layout_ready' may not be a direct prerequisite or that other factors (e.g., work_units, inventory deltas) influence the outcome. The skill in CU10-011 notes uncertainty due to conflicting cross-feedback cases where 'preview_ready' was absent post-action, but no definitive prerequisite conditions are identified.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready' and 'print_ready' not in available_outputs, processing_completed with added 'print_ready' and consumed 1 work_unit, remaining_calls decreased by 1 (evidence: CU10-012)
- When available_outputs does not contain 'raster_ready' and 'print_ready' not in available_outputs, candidate_void with consumed 1 work_unit, remaining_calls decreased by 1, work_order_ended set to true (evidence: CU10-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether other components (e.g., font_ready, layout_ready) could influence install_print success/failure beyond raster_ready's presence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain 'raster_ready' and required_output is not 'raster_ready', add 'raster_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and remaining_calls > 0 and work_units > 0, add 'runtime_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, operation_status is processing_completed (evidence: CU10-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'layout_ready' and 'screen_ready' is not present, add 'screen_ready' to available_outputs and consume 1 work_unit and 1 remaining_call (evidence: CU10-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU10-016)

The effect is unknown when no single branch applies.
