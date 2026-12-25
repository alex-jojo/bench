# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' && available_outputs contains 'font_ready' && available_outputs contains 'glyph_ready' && available_outputs contains 'layout_ready' && available_outputs contains 'runtime_ready' && available_outputs contains 'text_ready', add 'export_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU04-006)
- When required_output == 'export_ready' && (available_outputs does not contain 'font_ready' || available_outputs does not contain 'glyph_ready' || available_outputs does not contain 'layout_ready' || available_outputs does not contain 'runtime_ready' || available_outputs does not contain 'text_ready'), set candidate_voided to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU04-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not include font_ready and work_units ≥ 1, Add font_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains runtime_ready and work_order_ended is false and work_units >= 1 and remaining_calls >= 1, available_outputs adds glyph_ready, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain layout_ready, layout_ready is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, runtime_ready, text_ready and does not contain pdf_ready, add pdf_ready to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU04-010)
- When available_outputs does not contain all of font_ready, glyph_ready, layout_ready, runtime_ready, text_ready, mark work_order as ended, set candidate_voided to true, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'runtime_ready' and required_output is 'preview_ready', installs preview_ready, consumes 1 work unit, reduces remaining_calls by 1 (evidence: CU04-011)
- When available_outputs contains 'font_ready', 'glyph_ready', 'runtime_ready', 'text_ready' and required_output is 'preview_ready', installation fails with candidate_void, ends work order, consumes 1 work unit, reduces remaining_calls by 1 (evidence: CU04-003)

The effect is unknown when no single branch applies.

### Unresolved

- The success or failure of install_preview depends on factors not fully captured by available_outputs and required_output. The presence of runtime_ready is associated with success in some cases but not others, and the failure in CU04-003 lacks a clear prerequisite explanation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' && available_outputs contains 'layout_ready' && available_outputs contains 'preview_ready', added_outputs includes 'print_ready'; remaining_calls decreases by 1; work_units decreases by 1; operation_status is 'processing_completed' (evidence: CU04-012)
- When required_output == 'print_ready' && (available_outputs does not contain 'layout_ready' || available_outputs does not contain 'preview_ready'), operation_status is 'candidate_void'; work_order_ended becomes true; remaining_calls decreases by 1; work_units decreases by 1 (evidence: CU04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other prerequisites beyond layout_ready and preview_ready might affect install_print outcomes
- Whether resource exhaustion (work_units or remaining_calls) could independently cause candidate_void status

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'pdf_ready' and 'runtime_ready' and work_units >= 1, add 'raster_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set work_order_ended to false, set candidate_voided to false (evidence: CU04-013)
- When available_outputs does not contain 'pdf_ready' or 'runtime_ready' is missing or work_units < 1, set candidate_voided to true, set work_order_ended to true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'layout_ready' or 'screen_ready' are also required prerequisites for 'install_raster' despite their absence in some successful cases (e.g., CU04-R15 had 'layout_ready' but not 'screen_ready' in S4). The data does not conclusively establish if these components are required or incidental.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and work_units ≥ 1, Adds runtime_ready to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1, resulting in processing_completed (evidence: CU04-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not include screen_ready and work_units ≥ 1 and remaining_calls ≥ 1, Adds screen_ready to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and marks operation as processing_completed (evidence: CU04-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' && 'runtime_ready' in available_outputs, available_outputs adds 'text_ready'; remaining_calls decreases by 1; work_units decreases by 1; operation_status is processing_completed (evidence: CU04-016)

The effect is unknown when no single branch applies.
