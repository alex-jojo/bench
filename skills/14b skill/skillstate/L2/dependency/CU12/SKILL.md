# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready' and 'pdf_ready', add 'export_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU12-006)
- When available_outputs does not contain 'layout_ready' or 'pdf_ready', operation_status becomes 'candidate_void', consume 1 work unit and 1 remaining call (evidence: CU12-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains glyph_ready and runtime_ready, font_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU12-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == "glyph_ready" && available_outputs contains "runtime_ready", add "glyph_ready" to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains 'runtime_ready' and 'layout_ready' is not in available_outputs, Adds 'layout_ready' to available_outputs, decrements remaining_calls and work_units by 1 (evidence: CU12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready' and required_output is 'pdf_ready', adds 'pdf_ready' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1 (evidence: CU12-010)
- When available_outputs does not contain 'layout_ready', work_order_ended becomes true, candidate_voided becomes true, decrements work_units by 1, decrements remaining_calls by 1 (evidence: CU12-002)

The effect is unknown when no single branch applies.

### Unresolved

- The prerequisite relationship between 'layout_ready' and 'install_pdf' is inferred from contrasting outcomes but not explicitly stated in the environment rules. The presence of 'layout_ready' in available_outputs may be a critical condition for 'install_pdf' success, but this is not confirmed by explicit prerequisites in the tool definitions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'raster_ready' AND required_output is 'preview_ready', operation_status becomes 'processing_completed', adds 'preview_ready' to available_outputs, decrements remaining_calls and work_units by 1, and work_order_ended is set to false. (evidence: CU12-011)
- When available_outputs does not contain 'raster_ready' OR required_output is not 'preview_ready', operation_status becomes 'candidate_void', sets candidate_voided to true, decrements remaining_calls and work_units by 1, and work_order_ended is set to true. (evidence: CU12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready' and work_units >= 1 and remaining_calls >= 1, add 'print_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, mark operation as processing_completed (evidence: CU12-012)
- When available_outputs does not contain 'raster_ready' or work_units < 1 or remaining_calls < 1, mark candidate_voided as true, mark work_order_ended as true, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether other components besides 'raster_ready' might also be required for 'install_print' success, though current evidence points to 'raster_ready' as the critical factor

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not include 'raster_ready' and work_units ≥ 1 and remaining_calls ≥ 1, raster_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1. Submission succeeds if required_output is present in available_outputs after installation. (evidence: CU12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty, Adds runtime_ready to available_outputs, consumes one call and one work unit. This installation is a prerequisite for subsequent components, enabling their installation and eventual submission. (evidence: CU12-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, runtime_ready, and text_ready, screen_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU12-015)
- When available_outputs lacks font_ready, glyph_ready, raster_ready, runtime_ready, or text_ready, operation_status is candidate_void, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether all five prerequisites (font_ready, glyph_ready, raster_ready, runtime_ready, text_ready) are strictly necessary or if some are redundant

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not contain text_ready and work_units ≥ 1, Adds text_ready to available_outputs, decrements remaining_calls by 1, decrements work_units by 1 (evidence: CU12-016)

The effect is unknown when no single branch applies.
