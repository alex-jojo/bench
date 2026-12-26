# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' && 'export_ready' not in available_outputs && work_order_ended == false && candidate_voided == false && available_outputs contains 'layout_ready' && available_outputs contains 'pdf_ready' && available_outputs contains 'text_ready', install_export adds 'export_ready' to available_outputs, reduces remaining_calls by 1 and work_units by 1. If required_output is 'export_ready', submit_installation succeeds with publication_accepted. (evidence: CU05-005)
- When required_output == 'export_ready' && 'export_ready' not in available_outputs && work_order_ended == false && candidate_voided == false && available_outputs does not contain 'layout_ready' && available_outputs does not contain 'pdf_ready' && available_outputs does not contain 'text_ready', install_export triggers candidate_void, sets work_order_ended to true, reduces remaining_calls by 1 and work_units by 1. No outputs are added or removed besides the void status. (evidence: CU05-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export when required_output is 'export_ready' and 'export_ready' is not in available_outputs: one case results in processing_completed (CU05-005) and another in candidate_void (CU05-001). The difference in pre-action states (available_outputs) does not clearly explain the divergence, as S3 (successful) had additional components (layout_ready, pdf_ready, text_ready) compared to S1 (failed). No explicit prerequisites or resource constraints in the environment reference resolve this discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains glyph_ready and runtime_ready, and font_ready is not present, font_ready is added to available_outputs, remaining_calls decreases by 1, and work_units decreases by 1. (evidence: CU05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not include glyph_ready, glyph_ready is added to available_outputs, remaining_calls decreases by 1, and work_units decreases by 1 (evidence: CU05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs includes font_ready, glyph_ready, runtime_ready, and text_ready, Adds layout_ready to available_outputs, decreases remaining_calls by 1, and consumes 1 work unit (evidence: CU05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, runtime_ready, text_ready, pdf_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, operation_status is processing_completed (evidence: CU05-009)
- When available_outputs is missing any of font_ready, glyph_ready, layout_ready, runtime_ready, text_ready, candidate_voided is set to true, work_order_ended is set to true, work_units decreases by 1, remaining_calls decreases by 1, operation_status is candidate_void (evidence: CU05-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether additional dependencies beyond font_ready, glyph_ready, layout_ready, runtime_ready, and text_ready are required for install_pdf success in cases not explicitly covered by the provided examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, and text_ready, preview_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU05-010)
- When available_outputs is missing font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, or text_ready, candidate_voided is set to true, work_order_ended is set to true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty exists about whether layout_ready or other components (not explicitly listed) might also be prerequisites for install_preview, as their absence in some cases did not trigger voids (e.g., layout_ready in S2). The data does not conclusively determine if these components are required.
- The rule assumes that the presence of font_ready, glyph_ready, raster_ready, runtime_ready, screen_ready, and text_ready is sufficient for install_preview success. However, the training data does not confirm whether additional dependencies (e.g., specific order of installation or interactions with required_output) might affect outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' && 'print_ready' not in available_outputs && work_units >= 1, available_outputs adds 'print_ready'; remaining_calls decreases by 1; work_units decreases by 1 (evidence: CU05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain 'raster_ready' and work_units >= 1 and remaining_calls >= 1, Adds 'raster_ready' to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: CU05-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty, Adds runtime_ready to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: CU05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, runtime_ready, and text_ready, add screen_ready to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU05-014)
- When available_outputs does not contain font_ready, glyph_ready, raster_ready, runtime_ready, or text_ready, mark candidate_voided as true, end work_order, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not contain text_ready and required_output is text_ready, text_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, and submission succeeds with publication_accepted when required_output matches text_ready (evidence: CU05-015)

The effect is unknown when no single branch applies.
