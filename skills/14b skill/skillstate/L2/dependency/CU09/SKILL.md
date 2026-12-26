# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready' and 'pdf_ready', Adds 'export_ready' to available_outputs, consumes 1 work unit, reduces remaining_calls by 1 (evidence: CU09-007)
- When available_outputs does not contain 'layout_ready' or does not contain 'pdf_ready', Marks work_order_ended as true, consumes 1 work unit, reduces remaining_calls by 1, sets candidate_voided to true (evidence: CU09-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' && 'font_ready' not in available_outputs && work_units >= 1 && remaining_calls >= 1, add 'font_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and does not contain 'glyph_ready', Adds 'glyph_ready' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. (evidence: CU09-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain layout_ready and remaining_calls >= 1 and work_units >= 1, layout_ready is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1, and operation_status is processing_completed (evidence: CU09-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs includes font_ready, glyph_ready, layout_ready, and runtime_ready, adds pdf_ready to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and does not end the work order (evidence: CU09-011)
- When available_outputs lacks font_ready, glyph_ready, layout_ready, or runtime_ready, marks work_order as ended with candidate_voided status, decrements work_units by 1, decrements remaining_calls by 1, and ends the work order (evidence: CU09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When screen_ready in available_outputs, add preview_ready to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU09-012)
- When screen_ready not in available_outputs, set candidate_voided to true; set work_order_ended to true; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'pdf_ready' and 'raster_ready', available_outputs adds 'print_ready', remaining_calls decreases by 1, work_units decreases by 1, and work_order_ended remains false (evidence: CU09-013)
- When available_outputs does not contain 'pdf_ready' or 'raster_ready', candidate_voided becomes true, work_order_ended becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU09-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain raster_ready and work_order.required_output is raster_ready, raster_ready is added to available_outputs, decrementing work_units and remaining_calls by 1 each. (evidence: CU09-014)
- When available_outputs does not contain raster_ready and work_order.required_output is not raster_ready, operation_status is candidate_void, ending the work_order and decrementing work_units and remaining_calls by 1 each. (evidence: CU09-005)

The effect is unknown when no single branch applies.

### Unresolved

- The success of install_raster when required_output is not raster_ready (as in CU09-R13) contradicts the hypothesis that it only succeeds when required_output is raster_ready. The absence of a clear prerequisite distinction between successful and failed cases prevents definitive rule derivation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and required_output is not runtime_ready, Adds runtime_ready to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1. Enables submission of required_output once it is installed. (evidence: CU09-015)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other components besides runtime_ready have implicit prerequisites beyond runtime installation
- Whether inspect actions can be omitted when runtime is already installed

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'text_ready', Adds 'screen_ready' to available_outputs, consumes 1 work unit, reduces remaining_calls by 1, and does not void the work order. (evidence: CU09-016)
- When available_outputs does not contain 'text_ready', Marks work_order as candidate_voided, consumes 1 work unit, reduces remaining_calls by 1, and ends the work order. (evidence: CU09-006)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'layout_ready' is an optional prerequisite for 'install_screen' when 'text_ready' is present, as its absence in some successful cases (e.g., S3) did not prevent installation completion but its presence in others (e.g., S2) did not guarantee success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' && 'runtime_ready' in available_outputs && remaining_calls >= 1 && work_units >= 1, available_outputs += 'text_ready'; work_units -= 1; remaining_calls -= 1; operation_status = 'processing_completed'; added = ['text_ready']; removed = [] (evidence: CU09-017)

The effect is unknown when no single branch applies.
