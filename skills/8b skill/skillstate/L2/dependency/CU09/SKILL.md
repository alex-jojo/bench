# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready' and 'pdf_ready' and required_output is 'export_ready', install_export produces 'export_ready', consumes 1 work unit and 1 remaining call (evidence: CU09-001, CU09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about potential indirect dependencies or unobserved inventory changes affecting outcomes beyond the explicitly identified prerequisites 'layout_ready' and 'pdf_ready'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs, operation_status: processing_completed, work_units: -1, remaining_calls: -1, added: ['font_ready'] (evidence: CU09-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about interactions with prior installations like 'install_glyph' affecting success, though 17 out of 19 cases aligned with the rule.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and work_units > 0, add 'glyph_ready' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: CU09-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs and work_units >= 1, add 'layout_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU09-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready', available_outputs adds 'pdf_ready' (evidence: CU09-011)
- When available_outputs does not contain 'layout_ready', operation_status is 'candidate_void' (evidence: CU09-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready' and 'preview_ready' not in available_outputs, install_preview produces 'preview_ready', consumes 1 work unit, decreases remaining_calls by 1, adds 'preview_ready' to available_outputs (evidence: CU09-003, CU09-012)
- When available_outputs does not contain 'screen_ready' and 'preview_ready' not in available_outputs, install_preview results in candidate_void, consumes 1 work unit, decreases remaining_calls by 1, marks work_order_ended as true (evidence: CU09-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not contain 'print_ready' and required_output is 'print_ready', action results in candidate_void with work_units and remaining_calls reduced by 1, work_order_ended set to true, and candidate_voided set to true (evidence: CU09-004)
- When available_outputs contains 'print_ready' and required_output is 'print_ready', action results in processing_completed with 'print_ready' added to available_outputs, work_units and remaining_calls reduced by 1 (evidence: CU09-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_print: candidate_void (missing 'print_ready') vs processing_completed (with 'print_ready'). The exact prerequisite dependency for 'print_ready' remains uncertain due to inconsistent operation statuses across identical inputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs and 'layout_ready' in available_outputs and 'pdf_ready' in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'raster_ready' to available_outputs, consume 1 work unit, decrement remaining_calls by 1, and mark operation as processing_completed (evidence: CU09-014)
- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs and ('screen_ready' in available_outputs or 'text_ready' in available_outputs) and work_units >= 1 and remaining_calls >= 1, mark operation as candidate_void, consume 1 work unit, decrement remaining_calls by 1, and set work_order_ended to true (evidence: CU09-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for installing 'raster_ready' are not explicitly defined in the training data. The success of installation in some cases correlates with the presence of 'layout_ready' and 'pdf_ready', while failure occurs when 'screen_ready' or 'text_ready' are present instead. This ambiguity prevents a definitive rule without additional evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output == 'runtime_ready' and available_outputs does not contain 'runtime_ready' and work_units >= 1 and remaining_calls >= 1, add 'runtime_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU09-015)

The effect is unknown when no single branch applies.

### Unresolved

- The required_output field in some cases does not match the installed component, suggesting potential data inconsistencies. The installation of Runtime is consistently valid and produces 'runtime_ready' without prerequisites, but the exact relationship between required_output and component installation requires further clarification.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output == 'screen_ready' and 'layout_ready' in available_outputs and 'text_ready' in available_outputs and work_units >= 1, install_screen produces 'screen_ready', consumes 1 work_unit, and reduces remaining_calls by 1 (evidence: CU09-016)
- When required_output == 'screen_ready' and ('layout_ready' not in available_outputs or 'text_ready' not in available_outputs) and work_units >= 1, install_screen may fail with 'candidate_void' due to unobserved factors, even with prerequisites met (evidence: CU09-006)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'install_screen' remain uncertain due to conflicting evidence: success with 'layout_ready' and 'text_ready' present versus failure with those components absent but 'runtime_ready' available. No single condition explains all outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: CU09-017)

The effect is unknown when no single branch applies.
