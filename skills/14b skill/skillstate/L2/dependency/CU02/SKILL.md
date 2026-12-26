# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready' and does not contain 'export_ready', adds 'export_ready' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, operation_status is 'processing_completed' (evidence: CU02-006)
- When available_outputs does not contain 'layout_ready', sets candidate_voided to true, ends work_order, decrements work_units by 1, decrements remaining_calls by 1, operation_status is 'candidate_void' (evidence: CU02-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' && 'font_ready' not in available_outputs, available_outputs adds 'font_ready'; work_units decreases by 1; remaining_calls decreases by 1 (evidence: CU02-007)

The effect is unknown when no single branch applies.

### Unresolved

- Whether installing 'font_ready' when it is already present in available_outputs would fail or have no effect, as no such cases are recorded in the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not include 'glyph_ready', Adds 'glyph_ready' to available_outputs, decrements remaining_calls by 1, and decrements work_units by 1 (evidence: CU02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not include layout_ready, add layout_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU02-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' && available_outputs contains 'font_ready' && available_outputs contains 'runtime_ready', available_outputs adds 'pdf_ready'; remaining_calls decreases by 1; work_units decreases by 1; work_order_ended remains false; candidate_voided remains false (evidence: CU02-010)
- When required_output != 'pdf_ready' || (available_outputs does not contain 'font_ready' || available_outputs does not contain 'runtime_ready')), work_order_ended becomes true; candidate_voided becomes true; remaining_calls decreases by 1; work_units decreases by 1; available_outputs unchanged (evidence: CU02-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' && 'preview_ready' not in available_outputs, add 'preview_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; work_order_ended remains false; candidate_voided remains false (evidence: CU02-011)
- When required_output != 'preview_ready' || 'preview_ready' in available_outputs, set candidate_voided to true; end work_order; decrement remaining_calls by 1; decrement work_units by 1 (evidence: CU02-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready', adds 'print_ready' to available_outputs, decreases remaining_calls by 1, decreases work_units by 1, and marks operation as processing_completed (evidence: CU02-012)
- When available_outputs does not contain 'raster_ready', marks operation as candidate_void, sets work_order_ended to true, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: CU02-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains runtime_ready, add raster_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU02-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and required_output is any component output (export_ready, font_ready, etc.), Adds runtime_ready to available_outputs, decreases remaining_calls by 1, decreases work_units by 1 (evidence: CU02-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'layout_ready', installs 'screen_ready' (adds to available_outputs), decrements remaining_calls by 1, decrements work_units by 1, and does not void the image (evidence: CU02-015)
- When available_outputs does not contain 'layout_ready', installation attempt voids the image (sets candidate_voided to true), decrements remaining_calls by 1, decrements work_units by 1, and ends the work order (evidence: CU02-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs contains runtime_ready, adds text_ready to available_outputs, decreases work_units by 1, decreases remaining_calls by 1, and operation_status is processing_completed (evidence: CU02-016)

The effect is unknown when no single branch applies.
