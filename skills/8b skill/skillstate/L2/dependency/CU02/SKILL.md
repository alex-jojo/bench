# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' and available_outputs does not contain 'export_ready' and work_units >= 1 and (available_outputs contains 'font_ready' or available_outputs contains 'layout_ready' or available_outputs contains 'text_ready'), install_export produces 'export_ready', consumes 1 work unit and 1 remaining call, adds 'export_ready' to available_outputs, and sets operation_status to 'processing_completed' (evidence: CU02-006)
- When required_output == 'export_ready' and available_outputs does not contain 'export_ready' and work_units >= 1 and (available_outputs does not contain 'font_ready' and available_outputs does not contain 'layout_ready' and available_outputs does not contain 'text_ready'), install_export results in 'candidate_void', consumes 1 work unit and 1 remaining call, sets work_order_ended to true, and sets operation_status to 'candidate_void' (evidence: CU02-001)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs, add 'font_ready' to available_outputs, consume 1 work unit, and reduce remaining_calls by 1 (evidence: CU02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and required_output is not 'glyph_ready', add 'glyph_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU02-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, add 'layout_ready' to available_outputs; consume 1 work_unit and 1 remaining_call (evidence: CU02-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready' and 'font_ready' and 'glyph_ready' and 'runtime_ready' and 'text_ready', install_pdf produces 'pdf_ready', consumes 1 work unit and 1 remaining call, and sets operation_status to 'processing_completed' (evidence: CU02-010)
- When available_outputs does not contain 'layout_ready', install_pdf results in 'candidate_void' with operation_status 'candidate_void', consumes 1 work unit and 1 remaining call (evidence: CU02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about other unobserved prerequisites for install_pdf beyond 'layout_ready' based on cross-feedback analysis.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'layout_ready' in available_outputs and 'preview_ready' not in available_outputs, install_preview produces 'preview_ready', adds 'preview_ready' to available_outputs, consumes 1 work_unit and 1 remaining_call (evidence: CU02-011)
- When required_output == 'preview_ready' and ('layout_ready' not in available_outputs or 'preview_ready' in available_outputs), install_preview fails with candidate_void status, consumes 1 work_unit and 1 remaining_call (evidence: CU02-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains 'raster_ready' and required_output is 'print_ready', install_print produces 'print_ready' and consumes 1 work_unit, reducing remaining_calls by 1. The action succeeds with processing_completed if 'raster_ready' is present, otherwise candidate_void occurs. (evidence: CU02-012)
- When available_outputs does not contain 'raster_ready' and required_output is 'print_ready', install_print fails with candidate_void due to missing prerequisite 'raster_ready'. The action consumes 1 work_unit and reduces remaining_calls by 1. (evidence: CU02-004)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about other potential dependencies for 'install_print' not observed in the examples. The presence of 'raster_ready' is confirmed as necessary but not sufficient on its own.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'glyph_ready' and 'runtime_ready' and required_output is 'raster_ready', add 'raster_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU02-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and remaining_calls > 0 and work_units > 0, add 'runtime_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and mark as processing_completed (evidence: CU02-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not contain 'screen_ready' and (available_outputs contains 'font_ready' and 'glyph_ready' and 'layout_ready' and 'runtime_ready' and 'text_ready'), install_screen produces 'screen_ready', reduces work_units by 1, reduces remaining_calls by 1, and adds 'screen_ready' to available_outputs (evidence: CU02-015)
- When available_outputs does not contain 'screen_ready' and (available_outputs does not contain 'font_ready' or 'glyph_ready' or 'layout_ready' or 'runtime_ready' or 'text_ready'), install_screen results in 'candidate_void', reduces work_units by 1, reduces remaining_calls by 1, and 'screen_ready' remains uninstalled (evidence: CU02-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for successful 'install_screen' installation are not fully resolved. While the presence of 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', and 'text_ready' correlates with success, the absence of these components in some cases does not definitively determine failure. Additional evidence is required to confirm the precise dependency relationships.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'text_ready' to available_outputs, consume 1 work_unit, decrease remaining_calls by 1, and mark operation as processing_completed (evidence: CU02-016)

The effect is unknown when no single branch applies.
