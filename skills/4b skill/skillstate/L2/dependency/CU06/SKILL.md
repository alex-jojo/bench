# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready' and required_output is 'export_ready', operation_status = 'processing_completed', added = ['export_ready'], removed = [] (evidence: CU06-006)
- When available_outputs contains 'export_ready' and required_output is 'export_ready', operation_status = 'candidate_void', added = [], removed = [] (evidence: CU06-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export: one case shows success (CU06-R01) while another shows void (CU06-R02). The discrepancy may stem from unobserved prerequisites or differences in starting_stock configurations. The rule assumes required_output absence triggers success, but counterexamples suggest dependencies on unmet prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs, added: ['font_ready'], removed: [], delta: {remaining_calls: -1, work_units: -1} (evidence: CU06-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and available_outputs does not contain 'glyph_ready', add 'glyph_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: CU06-008)
- When required_output == 'glyph_ready' and available_outputs contains 'glyph_ready', action voids the image and ends the order (evidence: CU06-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between S5 and S15 when 'runtime_ready' is present but 'glyph_ready' is not yet added

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not include 'layout_ready' and required_output is 'layout_ready', Add 'layout_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1. If all required outputs are ready, submit_installation is valid. (evidence: CU06-009)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in two cases (S4 and S7) where predictions diverged from expected outcomes, likely due to incomplete dependency tracking.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output not in before_outputs and (font_ready not in before_outputs or glyph_ready not in before_outputs), candidate_void (evidence: CU06-002)
- When required_output not in before_outputs and (font_ready in before_outputs or glyph_ready in before_outputs), processing_completed (evidence: CU06-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in case outcomes (CU06-R10 shows void due to missing prerequisites, but CU06-R01 and CU06-R09 show success without explicit prerequisite checks). The rule's second branch may incorrectly assume prerequisites are present when they are not, violating the 'missing_processing_prerequisite' failure condition.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs, add 'preview_ready' to available_outputs; consume 1 work_unit; reduce remaining_calls by 1; mark operation as processing_completed (evidence: CU06-011)
- When required_output == 'preview_ready' and 'preview_ready' in available_outputs, mark operation as candidate_void; consume 1 work_unit; reduce remaining_calls by 1; mark candidate_voided as true (evidence: CU06-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_preview when required_output is 'preview_ready' and 'preview_ready' is present in available_outputs (CU06-003: candidate_void, CU06-011: processing_completed). The discrepancy may stem from differing initial conditions or unobserved variables in the counterexample.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs and work_units >= 1, added: ['print_ready'], removed: [], work_units: -1, remaining_calls: -1, status: 'processing_completed' (evidence: CU06-012)
- When required_output != 'print_ready' or 'print_ready' in available_outputs or work_units < 1, status: 'candidate_void', work_units: -1, remaining_calls: -1 (evidence: CU06-004)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains required_output and required_output is not raster_ready, candidate_void (evidence: CU06-005)
- When available_outputs contains required_output and required_output is raster_ready, processing_completed (evidence: CU06-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_raster when required_output is present but differs between work orders (text_ready vs. layout_ready). Evidence does not clarify whether the required_output must match the component being installed (raster_ready) or if other factors determine success/failure.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs contains no 'runtime_ready' and required_output is not 'runtime_ready', Add 'runtime_ready' to available_outputs, decrease work_units by 1, and mark 'runtime_ready' as added. Submission acceptance depends on other required outputs. (evidence: CU06-014)
- When available_outputs contains 'runtime_ready' or required_output is 'runtime_ready', No change to available_outputs or work_units. 'runtime_ready' is already present or not required. (evidence: CU06-014)

The effect is unknown when no single branch applies.

### Unresolved

- Runtime installation is a prerequisite but not a guaranteed enabler of submission acceptance without additional dependencies.
- Some required outputs (e.g., PDF) failed to meet expectations despite runtime installation, indicating unresolved conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not contain 'screen_ready' and 'screen_ready' is not in starting_stock, Add 'screen_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; mark 'screen_ready' as added in inventory_counts (evidence: CU06-015)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between installing 'screen_ready' in work_orders requiring different required_outputs (e.g., O1: glyph_ready vs. O5: screen_ready) are resolved by the environment's single-use installation rule, which voids the image if a component is already ready or prerequisites are missing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When action.name == 'install_text' and arguments.work_order_id == opening.initial.work_order_id, add 'text_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: CU06-016)

The effect is unknown when no single branch applies.
