# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, and layout_ready, install_export produces export_ready, reducing work_units by 1 and remaining_calls by 1 (evidence: CU11-006)
- When available_outputs lacks font_ready, glyph_ready, runtime_ready, or layout_ready, install_export fails with candidate_void status, reducing work_units by 1 and remaining_calls by 1 (evidence: CU11-001)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of pdf_ready in the successful case (CU11-006) is unexplained and may influence outcomes, but no direct evidence links it to the success or failure of install_export.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'glyph_ready' in available_outputs and 'runtime_ready' in available_outputs and 'font_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'font_ready' to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls, set operation_status to 'processing_completed' (evidence: CU11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'runtime_ready' in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'glyph_ready' to available_outputs, consume 1 work_unit and 1 remaining_call (evidence: CU11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready' and remaining_calls > 0 and work_units > 0, add 'layout_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU11-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'layout_ready' and work_units >= 1 and remaining_calls >= 1, add 'pdf_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, status: processing_completed (evidence: CU11-010)
- When available_outputs does not contain 'layout_ready' or work_units < 1 or remaining_calls < 1, status: candidate_void, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU11-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs, install_preview produces 'preview_ready', consumes 1 work unit and 1 remaining call, adds 'preview_ready' to available_outputs, and completes processing (evidence: CU11-011)
- When required_output == 'preview_ready' and 'preview_ready' in available_outputs, install_preview fails with 'candidate_void' due to duplicate installation, consumes 1 work unit and 1 remaining call, marks work_order as ended (evidence: CU11-003)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in CU11-003 may involve unobserved prerequisites or inventory deltas not captured in the provided data, as the required_output was absent but the installation failed despite the absence of 'preview_ready' in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include 'print_ready' and work_units > 0, add 'print_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU11-012)
- When available_outputs includes 'print_ready' or work_units == 0, no change to available_outputs, work_units and remaining_calls remain unchanged (evidence: CU11-004)

The effect is unknown when no single branch applies.

### Unresolved

- The exact conditions under which 'install_print' fails when 'print_ready' is absent remain uncertain, as the training data includes conflicting outcomes with identical pre-action states.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not include 'raster_ready' and remaining_calls > 0 and work_units > 0, add 'raster_ready' to available_outputs, reduce work_units by 1, reduce remaining_calls by 1 (evidence: CU11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs does not contain 'runtime_ready' and required_output != 'runtime_ready', Adds 'runtime_ready' to available_outputs, reduces remaining_calls and work_units by 1, and completes processing with status 'processing_completed' (evidence: CU11-014)

The effect is unknown when no single branch applies.

### Unresolved

- The Layout installation (S4) shows uncertainty in prediction but no counterexample exists. The rule assumes consistent behavior across all cases, but this uncertainty remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not contain 'screen_ready' and required_output is 'screen_ready', add 'screen_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU11-015)
- When available_outputs does not contain 'screen_ready' and required_output is not 'screen_ready', add 'screen_ready' to available_outputs, consume 1 work unit and 1 remaining call (evidence: CU11-015)

The effect is unknown when no single branch applies.

### Unresolved

- The failure in bucket CU11-005 may be due to additional unobserved prerequisites or conditions not captured in the provided data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and work_order_id == opening.initial.work_order_id and available_outputs does not contain 'text_ready' and work_units >= 1 and remaining_calls >= 1, add 'text_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: CU11-016)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about direct dependencies for 'text_ready' installation due to contradictions in case outcomes where 'candidate_void' differs from 'processing_completed'.
