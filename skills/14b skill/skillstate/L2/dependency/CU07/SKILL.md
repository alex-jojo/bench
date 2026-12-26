# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'raster_ready', Adds 'export_ready' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and does not end the work order. (evidence: CU07-006)
- When available_outputs does not contain 'raster_ready', Marks the work order as candidate_voided, decrements work_units by 1, decrements remaining_calls by 1, and ends the work order. (evidence: CU07-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain font_ready and work_units ≥ 1 and remaining_calls ≥ 1, add font_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU07-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and required_output is 'glyph_ready', add 'glyph_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain layout_ready and work_order_ended is false, add layout_ready to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, and set operation_status to processing_completed (evidence: CU07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready', adds 'pdf_ready' to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to 'processing_completed' (evidence: CU07-010)
- When available_outputs does not contain 'layout_ready', marks work_order_ended as true, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to 'candidate_void' (evidence: CU07-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, and text_ready, install_preview succeeds, adding preview_ready to available_outputs and decrementing work_units and remaining_calls by 1 (evidence: CU07-011)
- When available_outputs lacks at least one of font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, or text_ready, install_preview fails, marking work_order_ended and candidate_voided as true, decrementing work_units and remaining_calls by 1 (evidence: CU07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional unobserved prerequisites exist beyond font_ready, glyph_ready, layout_ready, runtime_ready, screen_ready, and text_ready for install_preview success

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include print_ready, install_print adds print_ready to available_outputs if prerequisites are met, but uncertainty remains about unlisted prerequisites. In some cases, install_print voids the image even when print_ready is absent, indicating a missing prerequisite not captured in available_outputs. (evidence: CU07-012, CU07-004)

The effect is unknown when no single branch applies.

### Unresolved

- The install_print action failed in cases where print_ready was absent (buckets CU07-004), contradicting the hypothesis that print_ready's absence alone determines success. The successful case (CU07-012) shows install_print can succeed when print_ready is absent, but the failure cases indicate an unlisted prerequisite may be required. The exact missing prerequisite remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, runtime_ready, and text_ready, Adds raster_ready to available_outputs, decreases remaining_calls by 1, decreases work_units by 1, and succeeds without irreversible failure (evidence: CU07-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty, Adds runtime_ready to available_outputs, decreases remaining_calls by 1, and consumes 1 work unit (evidence: CU07-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not include screen_ready, Adds screen_ready to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and does not end the work order. (evidence: CU07-015)
- When available_outputs includes screen_ready, No change to available_outputs, no work_units or remaining_calls change, and work_order_ended remains false. (evidence: CU07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_screen when screen_ready is absent: one bucket shows success (CU07-015) while another shows void (CU07-005). The void case lacks explicit prerequisites in tool descriptions, and the success cases confirm screen_ready addition. The discrepancy may stem from unrecorded dependencies or contextual factors not captured in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not contain text_ready and remaining_calls ≥ 1 and work_units ≥ 1, add text_ready to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, operation_status is processing_completed (evidence: CU07-016)

The effect is unknown when no single branch applies.
