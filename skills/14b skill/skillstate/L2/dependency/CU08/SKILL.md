# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain export_ready and required_output is export_ready, install_export adds export_ready to available_outputs, consumes 1 work unit and 1 call, and allows submission if required_output is fulfilled. (evidence: CU08-007)
- When available_outputs does not contain export_ready and required_output is not export_ready, install_export results in candidate_void, sets work_order_ended and candidate_voided to true, and consumes 1 work unit and 1 call. (evidence: CU08-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export when available_outputs lacks export_ready: one case (CU08-007) succeeded with required_output export_ready, while another (CU08-001) failed with required_output export_ready and layout_ready. The distinction between these scenarios remains unclear without additional data on prerequisites or work_order context.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not include font_ready, add font_ready to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' && available_outputs contains 'runtime_ready', available_outputs adds 'glyph_ready', work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, and text_ready, Add layout_ready to available_outputs. Decrease remaining_calls by 1. Decrease work_units by 1. (evidence: CU08-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs does not include pdf_ready and required_output is pdf_ready, candidate_voided is set to true, work_order_ended is set to true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU08-002)
- When available_outputs does not include pdf_ready and required_output is not pdf_ready, pdf_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU08-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_pdf when required_output is pdf_ready and pdf_ready is not in available_outputs: sometimes results in candidate_void (CU08-002), sometimes in processing_completed (CU08-011). The distinction between these cases is not fully explained by the provided training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready', installs 'preview_ready', consumes 1 work unit and 1 remaining call, does not end the work order (evidence: CU08-012)
- When available_outputs does not contain 'screen_ready', fails with 'candidate_void', ends the work order, consumes 1 work unit and 1 remaining call (evidence: CU08-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, screen_ready, text_ready but not layout_ready or raster_ready, candidate_voided becomes true, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU08-004)
- When available_outputs contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready but not print_ready, print_ready is added to available_outputs, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains runtime_ready and required_output is not already present in available_outputs, adds raster_ready to available_outputs, consumes 1 work unit, and decrements remaining_calls by 1 (evidence: CU08-014)
- When available_outputs contains runtime_ready and required_output is already present in available_outputs, installation voids the candidate status, consumes 1 work unit, decrements remaining_calls by 1, and ends the work order (evidence: CU08-005)

The effect is unknown when no single branch applies.

### Unresolved

- The missing prerequisite in the failed case (CU08-005) is not explicitly identified in the training data, making it uncertain whether the failure was due to an unmet dependency beyond runtime_ready or an unnecessary installation attempt when the required_output was already satisfied.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output != 'runtime_ready' && !available_outputs.includes('runtime_ready'), Add 'runtime_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU08-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains font_ready, Adds screen_ready to available_outputs, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to processing_completed (evidence: CU08-016)
- When available_outputs does not contain font_ready, Sets candidate_voided to true, ends work_order, decrements work_units by 1, decrements remaining_calls by 1, and sets operation_status to candidate_void (evidence: CU08-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' && 'text_ready' not in available_outputs && work_units >= 1 && remaining_calls >= 1, available_outputs adds 'text_ready'; work_units decreases by 1; remaining_calls decreases by 1 (evidence: CU08-017)

The effect is unknown when no single branch applies.
