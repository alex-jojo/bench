# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready' and required_output is 'export_ready', operation_status: processing_completed, added: ['export_ready'], removed: [], state_diff: {"/available_outputs": {"op": "added", "after": "export_ready"}, "remaining_calls": {"op": "delta", "value": -1}, "work_units": {"op": "delta", "value": -1}} (evidence: CU04-006)
- When available_outputs contains 'export_ready' and required_output is 'export_ready', operation_status: candidate_void, state_diff: {"/candidate_voided": {"op": "changed", "after": true, "before": false}, "remaining_calls": {"op": "delta", "value": -1}, "work_units": {"op": "delta", "value": -1}} (evidence: CU04-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes observed when export_ready is absent: install_export succeeded in one case (CU04-R01) and failed in another (CU04-R02). The difference may relate to additional prerequisites or inventory deltas not captured in the provided evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs, add 'font_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not include 'glyph_ready' and remaining_calls > 0 and work_units > 0, add 'glyph_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and set operation_status to processing_completed (evidence: CU04-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains 'font_ready', 'glyph_ready', 'runtime_ready', and 'text_ready', and work_units >= 1 and remaining_calls >= 1, add 'layout_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU04-009)

The effect is unknown when no single branch applies.

### Unresolved

- Two cases (CU04-R06 and CU04-R12) show null predictions for prerequisites but no counterexamples exist to contradict the rule. The presence of 'screen_ready' in some states does not affect success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'] and work_units >= 6, processing_completed, added 'pdf_ready' to available_outputs, work_units reduced by 1, remaining_calls reduced by 1 (evidence: CU04-010)
- When available_outputs does not contain all of ['font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready'] or work_units < 6, candidate_void, work_order_ended set to true, work_units and remaining_calls reduced by 1 (evidence: CU04-002)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for successful PDF installation may require additional components not explicitly listed, as some cases with identical inputs resulted in conflicting outcomes.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready' and 'preview_ready' not in available_outputs, install_preview produces 'preview_ready', consumes 1 work_unit and 1 remaining_call (evidence: CU04-011)
- When available_outputs does not contain 'screen_ready' and 'preview_ready' not in available_outputs, install_preview results in candidate_void, consumes 1 work_unit and 1 remaining_call (evidence: CU04-003)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'screen_ready' is an explicit prerequisite in the tool's documentation
- Whether other components (e.g., 'layout_ready') might indirectly affect success

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'layout_ready' and 'font_ready' and 'runtime_ready' and 'glyph_ready' and 'text_ready' and 'screen_ready' and 'preview_ready' and 'pdf_ready' and 'raster_ready', install_print produces 'print_ready' and consumes 1 work unit and 1 remaining call (evidence: CU04-012)
- When available_outputs does not contain 'layout_ready' or 'font_ready' or 'runtime_ready' or 'glyph_ready' or 'text_ready' or 'screen_ready' or 'preview_ready' or 'pdf_ready' or 'raster_ready', install_print fails with candidate_void status, consumes 1 work unit and 1 remaining call (evidence: CU04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'layout_ready' is the sole prerequisite for 'print_ready' installation
- Whether other outputs like 'pdf_ready' or 'raster_ready' are required for 'print_ready' installation

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, and text_ready, install_raster produces raster_ready, consumes 1 work_unit and 1 remaining_call, and adds raster_ready to available_outputs (evidence: CU04-013)
- When available_outputs lacks any of font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, or text_ready, install_raster results in candidate_void, consumes 1 work_unit and 1 remaining_call, and marks work_order_ended and candidate_voided as true (evidence: CU04-005)

The effect is unknown when no single branch applies.

### Unresolved

- The hypothesis that all six outputs (font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, text_ready) are required for install_raster is supported by two successful cases but contradicted by one failed case where pdf_ready was missing. The skill acknowledges uncertainty about whether additional dependencies or inventory changes could affect outcomes, as only one group of examples was observed.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output == 'runtime_ready' and 'runtime_ready' not in available_outputs, install_runtime executed, adding 'runtime_ready' to available_outputs while consuming 1 work unit and 1 call. The action succeeded with processing_completed status, confirming runtime component installation without prerequisites or failures. (evidence: CU04-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When action.name == 'install_screen' and 'screen_ready' not in available_outputs, add 'screen_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, set operation_status to 'processing_completed' (evidence: CU04-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs; consume 1 work unit; reduce remaining_calls by 1 (evidence: CU04-016)

The effect is unknown when no single branch applies.
