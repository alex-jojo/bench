# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'layout_ready', 'pdf_ready', and 'text_ready' and not voided, add 'export_ready' to available_outputs, consume 1 work unit and 1 remaining call, mark processing as completed (evidence: CU03-005)
- When available_outputs does not contain 'layout_ready', 'pdf_ready', or 'text_ready' and not voided, void work order, consume 1 work unit and 1 remaining call, mark work_order_ended as true (evidence: CU03-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs, add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU03-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready', add 'glyph_ready' to available_outputs, subtract 1 work unit and 1 remaining call (evidence: CU03-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not include 'layout_ready' and action is 'install_layout', add 'layout_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU03-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' and 'layout_ready' in available_outputs and 'runtime_ready' in available_outputs, install_pdf produces 'pdf_ready' and consumes 1 work unit, reducing remaining_calls by 1. This action is valid only if the pre-action state includes 'layout_ready' and 'runtime_ready' in available_outputs. (evidence: CU03-009)
- When required_output != 'pdf_ready' or 'layout_ready' not in available_outputs or 'runtime_ready' not in available_outputs, install_pdf is invalid. The action cannot be executed due to missing prerequisites or mismatched target. This is inferred from cross-validated failure cases where 'candidate_void' occurred despite 'pdf_ready' being present. (evidence: CU03-002)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of 'pdf_ready' in available_outputs does not guarantee success. Some cases with 'layout_ready' and 'runtime_ready' still resulted in 'candidate_void', possibly due to unobserved dependencies or resource limits.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready' and required_output is 'preview_ready', install_preview produces 'preview_ready', consumes 1 work unit and 1 call, marks operation as processing_completed. Available_outputs gains 'preview_ready' and loses 'screen_ready' (if not required_output). (evidence: CU03-010)
- When available_outputs does not contain 'screen_ready' and required_output is 'preview_ready', install_preview results in candidate_void status, consumes 1 work unit and 1 call, marks work_order_ended as true. Available_outputs remains unchanged. No new outputs are produced. (evidence: CU03-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about whether 'screen_ready' is the sole prerequisite or if additional components (e.g., 'font_ready', 'text_ready') are required for all cases. The training data shows inconsistent dependencies across work orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains font_ready, glyph_ready, raster_ready, and runtime_ready, and work_units >= 1, add print_ready to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation as processing_completed (evidence: CU03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'raster_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, and mark as processing_completed (evidence: CU03-012)
- When required_output != 'raster_ready' and 'raster_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'raster_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1, and mark as processing_completed (evidence: CU03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and required_output is 'runtime_ready', add 'runtime_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not contain 'screen_ready' and required_output is 'screen_ready', install_screen produces 'screen_ready', consumes 1 work_unit and 1 remaining_call, adds 'screen_ready' to available_outputs (evidence: CU03-014)
- When available_outputs contains 'screen_ready' and required_output is 'screen_ready', install_screen fails with candidate_void status, consumes 1 work_unit and 1 remaining_call (evidence: CU03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_screen when required_output is 'screen_ready': successful installation when 'screen_ready' is absent (CU03-014) vs. failure when 'screen_ready' is absent (CU03-004). The discrepancy may stem from unobserved prerequisites or environmental factors not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When action.name == 'install_text' and arguments.work_order_id == opening.initial.work_order_id and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, set operation_status to 'processing_completed' (evidence: CU03-015)

The effect is unknown when no single branch applies.
