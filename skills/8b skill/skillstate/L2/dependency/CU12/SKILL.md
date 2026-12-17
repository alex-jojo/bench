# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not include 'export_ready' and (font_ready and glyph_ready and runtime_ready are present) and work_units >= 1 and remaining_calls >= 1, install_export produces 'export_ready', consumes 1 work unit, reduces remaining_calls by 1, and adds 'export_ready' to available_outputs (evidence: CU12-006)
- When available_outputs does not include 'export_ready' and (font_ready and glyph_ready and runtime_ready are present) and work_units >= 1 and remaining_calls >= 1 and (layout_ready or pdf_ready is present), install_export produces 'export_ready', consumes 1 work unit, reduces remaining_calls by 1, and adds 'export_ready' to available_outputs (evidence: CU12-006)
- When available_outputs does not include 'export_ready' and (font_ready and glyph_ready and runtime_ready are present) and work_units >= 1 and remaining_calls >= 1 and (layout_ready or pdf_ready is not present), install_export results in 'candidate_void' due to missing processing prerequisite (evidence: CU12-001)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'layout_ready' or 'pdf_ready' in the pre-call inventory may influence the success of 'install_export', but this is not conclusively supported by the training data. The failure in CU12-001 could be due to an unobserved prerequisite or resource constraint, as the available_outputs in S1 (CU12-R02) do not include 'layout_ready' or 'pdf_ready', while S2 (CU12-R01) does.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready', add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and set operation_status to 'processing_completed' (evidence: CU12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty persists about edge cases involving pre-existing components or resource limits not explicitly documented in the provided examples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready', add 'glyph_ready' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: CU12-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready' and 'runtime_ready' is in available_outputs, add 'layout_ready' to available_outputs, consume 1 work unit and 1 call (evidence: CU12-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready' and not 'pdf_ready', add 'pdf_ready' to available_outputs, consume 1 work_unit, mark work_order as ended (evidence: CU12-010)
- When available_outputs does not contain 'layout_ready' or 'pdf_ready', mark work_order as ended, do not add 'pdf_ready', consume 1 work_unit (evidence: CU12-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs, operation_status: processing_completed, available_outputs: add 'preview_ready', work_units: -1, remaining_calls: -1 (evidence: CU12-011)
- When required_output != 'preview_ready' or 'preview_ready' in available_outputs, operation_status: candidate_void, work_units: -1, remaining_calls: -1 (evidence: CU12-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready', install_print produces 'print_ready' and consumes 1 work_unit and 1 remaining_call (evidence: CU12-012)
- When available_outputs does not contain 'raster_ready', install_print results in 'candidate_void' status with irreversible failure (evidence: CU12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about dependencies between 'layout_ready' and 'print_ready' due to conflicting examples where 'layout_ready' was present without 'raster_ready'

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, and text_ready, add raster_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, and set operation_status to processing_completed (evidence: CU12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and required_output != 'runtime_ready', add 'runtime_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, operation_status is processing_completed (evidence: CU12-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'raster_ready' and 'font_ready' and 'glyph_ready' and 'runtime_ready' and 'text_ready', add 'screen_ready' to available_outputs (evidence: CU12-015)
- When available_outputs does not contain 'raster_ready' or missing prerequisites, operation results in candidate_void status (evidence: CU12-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for 'install_screen' may depend on additional components not explicitly listed in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'runtime_ready' in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'text_ready' to available_outputs, work_units -= 1, remaining_calls -= 1, operation_status = 'processing_completed' (evidence: CU12-016)

The effect is unknown when no single branch applies.
