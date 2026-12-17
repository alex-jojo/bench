# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready' and 'text_ready' and 'pdf_ready', processing_completed with added 'export_ready' and consumed 1 work_unit and 1 remaining_call (evidence: CU06-006)
- When available_outputs does not contain 'layout_ready' or 'text_ready' or 'pdf_ready', candidate_void with consumed 1 work_unit and 1 remaining_call (evidence: CU06-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and required_output is not 'font_ready', add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU06-007)
- When available_outputs does not contain 'font_ready' and required_output is 'font_ready', add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and required_output is not 'glyph_ready', add 'glyph_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: CU06-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about cases where runtime_ready's presence is strictly necessary or merely coincidental. Cross-validation shows no contradictions, but two unknown cases persist, leaving direct dependencies partially unobserved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', and required_output is 'layout_ready' and work_order_id == opening.initial.work_order_id, add 'layout_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: CU06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the seventh case (O7) where 'candidate_void' prediction conflicts with 'processing_completed' expectation, but no counterexamples exist to challenge the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains layout_ready, add pdf_ready to available_outputs, consume 1 work unit, reduce remaining_calls by 1 (evidence: CU06-010)
- When available_outputs does not contain layout_ready, result in candidate_void status, consume 1 work unit, reduce remaining_calls by 1 (evidence: CU06-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready' and required_output is 'preview_ready', install_preview produces 'preview_ready', work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU06-011)

The effect is unknown when no single branch applies.

### Unresolved

- The absence of 'screen_ready' in available_outputs leads to 'candidate_void' status, but no direct prerequisite rule is explicitly documented for all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs, add 'print_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, mark work_order_ended as true, and set operation_status to processing_completed (evidence: CU06-012)
- When required_output != 'print_ready' or 'print_ready' in available_outputs, mark work_order_ended as true, set operation_status to candidate_void, reduce remaining_calls by 1, consume 1 work unit (evidence: CU06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output != 'text_ready', add raster_ready to available_outputs, work_units -1, remaining_calls -1 (evidence: CU06-013)
- When required_output == 'text_ready', candidate_void, work_units -1, remaining_calls -1 (evidence: CU06-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output != 'runtime_ready' and available_outputs does not contain 'runtime_ready' and work_units > 0, add 'runtime_ready' to available_outputs, consume 1 work unit, and decrement remaining_calls by 1 (evidence: CU06-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output == 'screen_ready' and 'screen_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'screen_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: CU06-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs contains font_ready, glyph_ready, and runtime_ready but does not contain text_ready, and required_output is text_ready, and work_units >= 1 and remaining_calls >= 1, install_text produces text_ready, consumes 1 work_unit and 1 remaining_call (evidence: CU06-016)

The effect is unknown when no single branch applies.
