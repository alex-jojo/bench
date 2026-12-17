# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output not in available_outputs and work_units >= 1, produce 'export_ready', consume 1 work unit, set operation_status to 'processing_completed' (evidence: CU05-005)
- When required_output in available_outputs or work_units < 1, set operation_status to 'candidate_void', consume 1 work unit, decrement remaining_calls (evidence: CU05-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export when required_output is not present: success in CU05-005 and failure in CU05-001. No clear prerequisite distinction in available_outputs between these cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When action.name == 'install_font' and arguments.work_order_id == opening.initial.work_order_id and required_output != 'font_ready' and 'font_ready' not in available_outputs, add 'font_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, status: processing_completed (evidence: CU05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready', add 'glyph_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU05-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready' and remaining_calls > 0 and work_units > 0, add 'layout_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation as processing_completed without irreversible failure (evidence: CU05-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'font_ready' and 'layout_ready' and 'runtime_ready' and 'text_ready', operation_status is processing_completed; added 'pdf_ready' to available_outputs; work_units decreased by 1; remaining_calls decreased by 1 (evidence: CU05-009)
- When available_outputs does not contain 'font_ready' or 'layout_ready' or 'runtime_ready' or 'text_ready', operation_status is candidate_void; work_order_ended is true; candidate_voided is true; work_units and remaining_calls decreased by 1 (evidence: CU05-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about indirect dependencies not observed in examples. The presence of 'glyph_ready' and other components may influence outcomes but are not explicitly tied to PDF installation success or failure in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready', processing_completed with 'preview_ready' added to available_outputs and work_units reduced by 1, remaining_calls reduced by 1 (evidence: CU05-010)
- When available_outputs does not contain 'screen_ready', candidate_void with work_units and remaining_calls reduced by 1 (evidence: CU05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'raster_ready' in available_outputs and 'runtime_ready' in available_outputs and 'text_ready' in available_outputs and submission_tool == 'submit_installation', add 'print_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does_not_include 'raster_ready', add 'raster_ready' to available_outputs, consume 1 remaining_call and 1 work_unit (evidence: CU05-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output != 'runtime_ready' and 'runtime_ready' not in available_outputs, install_runtime produces 'runtime_ready', reduces remaining_calls by 1, reduces work_units by 1, and adds 'runtime_ready' to available_outputs (evidence: CU05-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, raster_ready, and text_ready, and required_output is not present, add screen_ready to available_outputs, reduce work_units by 1, reduce remaining_calls by 1, and mark operation as processing_completed (evidence: CU05-014)
- When available_outputs lacks any of font_ready, glyph_ready, runtime_ready, raster_ready, or text_ready, or required_output is already present, mark operation as candidate_void, reduce work_units by 1, reduce remaining_calls by 1, and mark work_order_ended as true (evidence: CU05-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, install_text produces 'text_ready', decrements remaining_calls by 1, and consumes 1 work_unit if available (evidence: CU05-015)

The effect is unknown when no single branch applies.
