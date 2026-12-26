# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not include export_ready and work_order_ended is false and available_outputs contains font_ready, glyph_ready, runtime_ready, install_export results in candidate_void and consumes 1 work_unit and 1 remaining_call (evidence: CU03-001)
- When available_outputs does not include export_ready and work_order_ended is false and available_outputs contains font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready, install_export adds export_ready to available_outputs and consumes 1 work_unit and 1 remaining_call (evidence: CU03-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export when available_outputs lacks export_ready: one case results in processing_completed with export_ready added (CU03-005), another results in candidate_void (CU03-001). No clear distinction in pre-action state facts (available_outputs, work_units, remaining_calls) explains the divergence. The presence of additional components (layout, pdf, text) in the successful case may imply unobserved prerequisites, but this is not explicitly stated in the environment rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain font_ready and work_units ≥ 1, add font_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and work_units > 0, glyph_ready is added to available_outputs; remaining_calls decreases by 1; work_units decreases by 1 (evidence: CU03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain layout_ready and required_output is not layout_ready, Adds layout_ready to available_outputs, consumes one work unit and one remaining call. Submission is accepted if required_output is satisfied. (evidence: CU03-008)
- When available_outputs does not contain layout_ready and required_output is layout_ready, Adds layout_ready to available_outputs, consumes one work unit and one remaining call. Submission is accepted. (evidence: CU03-008)

The effect is unknown when no single branch applies.

### Unresolved

- Dependency relationships between required_output and installed components are not explicitly defined in the environment reference or training data. The acceptance of submissions in cases where required_output is unrelated to layout_ready (e.g., export_ready in CU03-R01) suggests additional implicit conditions not captured in the provided evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains layout_ready, Adds pdf_ready to available_outputs, consumes one work unit and one remaining call. The work order remains active unless submission is triggered. (evidence: CU03-009)
- When available_outputs does not contain layout_ready, Marks the candidate as voided, ends the work order, and consumes one work unit and one remaining call. (evidence: CU03-002)

The effect is unknown when no single branch applies.

### Unresolved

- The evidence does not confirm whether raster_ready is a strict dependency or incidental in cases where layout_ready is present. Some completions with layout_ready but absent raster_ready suggest raster_ready is not required, but this remains unverified.
- The submission in CU03-R01 (required_output: export_ready) was accepted after install_pdf, but no explicit dependency between pdf_ready and export_ready was recorded. This may indicate an unobserved relationship or a data discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, runtime_ready, and screen_ready, preview_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, and work_order_ended remains false (evidence: CU03-010)
- When available_outputs lacks required prerequisites (e.g., layout_ready, raster_ready, or others), candidate_voided is set to true, work_order_ended is set to true, work_units decreases by 1, and remaining_calls decreases by 1 (evidence: CU03-003)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for install_preview are not explicitly defined in the training data. While raster_ready and runtime_ready were present in the successful case (CU03-R11), other cases failed despite having font_ready, glyph_ready, and runtime_ready but missing layout_ready or other components. The distinction between direct prerequisites and incidental stock remains unclear.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include 'print_ready' and required_output is 'print_ready', Adds 'print_ready' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1 (evidence: CU03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' && 'raster_ready' not in available_outputs && work_units >= 1, add 'raster_ready' to available_outputs, remaining_calls -= 1, work_units -= 1 (evidence: CU03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty, Adds runtime_ready to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: CU03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, and runtime_ready, Adds screen_ready to available_outputs, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: CU03-014)
- When available_outputs does not contain raster_ready, Marks work_order as ended, voided, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: CU03-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs contains 'runtime_ready' or starting_stock is empty, Adds 'text_ready' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1 (evidence: CU03-015)

The effect is unknown when no single branch applies.
