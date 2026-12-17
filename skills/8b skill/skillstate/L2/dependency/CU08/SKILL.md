# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready', 'pdf_ready', and 'raster_ready', add 'export_ready' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: CU08-007)
- When available_outputs does not contain 'layout_ready', 'pdf_ready', and 'raster_ready', operation_status: candidate_void, work_order_ended: true, candidate_voided: true, consume 1 work_unit and 1 remaining_call (evidence: CU08-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains 'glyph_ready' and 'runtime_ready' and required_output is 'font_ready', add 'font_ready' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: CU08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and work_units >= 1 and remaining_calls >= 1, add 'glyph_ready' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: CU08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, add 'layout_ready' to available_outputs, consume 1 work unit and 1 call (evidence: CU08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs does not contain 'pdf_ready' and required_output is 'pdf_ready' and available_outputs contains 'runtime_ready', processing_completed with 'pdf_ready' added to available_outputs, work_units reduced by 1, remaining_calls reduced by 1 (evidence: CU08-011)
- When available_outputs does not contain 'pdf_ready' and required_output is not 'pdf_ready' and available_outputs contains 'runtime_ready', candidate_void with work_order_ended set to true, work_units reduced by 1, remaining_calls reduced by 1 (evidence: CU08-002)

The effect is unknown when no single branch applies.

### Unresolved

- The role of 'runtime_ready' as a prerequisite for 'install_pdf' remains uncertain due to conflicting examples where 'runtime_ready' was present in both success and failure cases.
- The exact condition distinguishing success and failure when 'pdf_ready' is not present in available_outputs is unresolved, as the required_output varies across work orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready', adds 'preview_ready' to available_outputs, consumes 1 work_unit and 1 remaining_call, operation_status is processing_completed (evidence: CU08-012)
- When available_outputs does not contain 'screen_ready', marks work_order as ended with candidate_void, consumes 1 work_unit and 1 remaining_call, operation_status is candidate_void (evidence: CU08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, and text_ready, add print_ready to available_outputs; consume 1 work_unit and 1 remaining_call; status is processing_completed (evidence: CU08-013)
- When available_outputs lacks font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, or text_ready, mark work_order as candidate_void; consume 1 work_unit and 1 remaining_call; status is candidate_void (evidence: CU08-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'layout_ready', produce 'raster_ready', consume 1 work_unit, reduce remaining_calls by 1 (evidence: CU08-014)
- When available_outputs does not contain 'layout_ready', result in candidate_void, consume 1 work_unit, reduce remaining_calls by 1 (evidence: CU08-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and required_output != 'runtime_ready', add 'runtime_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU08-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output != 'screen_ready' and available_outputs contains 'font_ready', 'runtime_ready', and 'text_ready', produce 'screen_ready', consume 1 work unit, reduce remaining_calls by 1, add 'screen_ready' to available_outputs (evidence: CU08-016)
- When required_output == 'screen_ready' and available_outputs missing 'font_ready', 'runtime_ready', or 'text_ready', void work_order, consume 1 work unit, reduce remaining_calls by 1, mark as candidate_void (evidence: CU08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and available_outputs contains ['font_ready', 'glyph_ready', 'runtime_ready'] and work_units >= 1 and remaining_calls >= 1, add 'text_ready' to available_outputs, work_units -= 1, remaining_calls -= 1, status = 'processing_completed' (evidence: CU08-017)

The effect is unknown when no single branch applies.
