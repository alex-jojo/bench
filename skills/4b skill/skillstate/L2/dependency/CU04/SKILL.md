# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready' and required_prerequisites are missing, candidate_void (missing_processing_prerequisite) (evidence: CU04-001)
- When available_outputs does not contain 'export_ready' and required_prerequisites are present, processing_completed (successfully added 'export_ready') (evidence: CU04-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export on CU04-R02 (candidate_void vs processing_completed) depend on pre-call availability of 'glyph_ready' or 'layout_ready' as prerequisites, which are not explicitly defined in the training evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and required_output is 'font_ready', Add 'font_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1, and mark operation as processing_completed. Submit_installation is valid when all requested outputs are ready. (evidence: CU04-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs, add 'glyph_ready' to available_outputs; consume 1 work_unit; if 'glyph_ready' is in available_outputs and required_output == 'glyph_ready', submit_installation is accepted (evidence: CU04-008)
- When required_output == 'glyph_ready' and 'glyph_ready' in available_outputs, install_glyph is invalid; voids the image and ends the order (evidence: CU04-008)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'glyph_ready' depends on 'runtime_ready' (present in 6/10 cases) or missing prerequisites (e.g., 'export_ready') affect submission acceptance.
- Conflicting outcomes in 3 cases (e.g., 'candidate_void', 'publication_rejected') despite 'glyph_ready' being added.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready' and required_output is 'layout_ready', add 'layout_ready' to available_outputs; decrement remaining_calls and work_units by 1 (evidence: CU04-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' and available_outputs contains 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready', add 'pdf_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: CU04-010)
- When required_output != 'pdf_ready' or available_outputs missing 'font_ready', 'glyph_ready', 'layout_ready', 'runtime_ready', 'text_ready', result in 'candidate_void' with no output added or removed (evidence: CU04-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output not in available_outputs, install_preview: Attempt to install the locked Preview component. If 'preview_ready' is not present in available_outputs, the action is executed, adding 'preview_ready' to available_outputs and consuming 1 work unit. If 'preview_ready' is already present, the action is skipped. (evidence: CU04-011)
- When required_output in available_outputs, install_preview: The action is skipped as 'preview_ready' is already present in available_outputs. No changes to the state or work units occur. (evidence: CU04-003)

The effect is unknown when no single branch applies.

### Unresolved

- The outcome of 'install_preview' when 'preview_ready' is missing depends on the pre-action state and the presence of the required_output, leading to conflicting results in the training evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not contain 'print_ready' and work_units >= 5, add 'print_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU04-012)
- When available_outputs contains 'print_ready' or work_units < 5, set operation_status to 'candidate_void', mark candidate_voided as true, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_print with matching work_order_id and sufficient work_units, where one case succeeds and two fail despite similar preconditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs, add 'raster_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation as processing_completed (evidence: CU04-013)
- When required_output != 'raster_ready' or 'raster_ready' in available_outputs, mark operation as candidate_void; decrease work_units by 1; decrease remaining_calls by 1 (evidence: CU04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_raster in O3 (required_output: print_ready) where 'raster_ready' was added to available_outputs, suggesting the rule may not strictly depend on required_output matching the installed component.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output == 'runtime_ready' and 'runtime_ready' not in available_outputs, add: ['runtime_ready'], subtract: {work_units: 1, remaining_calls: 1}, status: 'processing_completed' (evidence: CU04-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When arguments.work_order_id == opening.initial.work_order_id and work_units ≥ 1, Add 'screen_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1. No removals. Success if no irreversible_failure in observations. (evidence: CU04-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and available_outputs contains 'font_ready', 'glyph_ready', and 'runtime_ready', Add 'text_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1. The required_output 'text_ready' is confirmed in 10/12 cases with no missing prerequisites, though 2 cases show system anomalies (null prediction or candidate_void) that may indicate unexplained failures. (evidence: CU04-016)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about direct prerequisites for 'install_text' in cases where 'runtime_ready' is already present.
- Anomalies in 2 cases where 'install_text' resulted in 'candidate_void' or 'null' predictions despite successful installation.
