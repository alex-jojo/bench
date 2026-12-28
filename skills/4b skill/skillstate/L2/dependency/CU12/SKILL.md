# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output not in available_outputs, candidate_void (evidence: CU12-001, CU12-006)
- When required_output in available_outputs, processing_completed (evidence: CU12-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between CU12-001 and CU12-006: install_export with required_output not in available_outputs produced conflicting outcomes (candidate_void vs. processing_completed).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains 'glyph_ready' and 'runtime_ready' and required_output is 'font_ready', add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1, and submit_installation is valid once 'font_ready' is added (evidence: CU12-007)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in two null predictions for 'install_font' in CU12-007, but outcomes align with rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and 'runtime_ready' is present, Add 'glyph_ready' to available_outputs, consume 1 work_unit, reduce remaining_calls by 1, mark operation_status as 'processing_completed' (evidence: CU12-008)
- When available_outputs contains 'glyph_ready' or 'runtime_ready' is absent, No action taken (installation voided) (evidence: CU12-008)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in 2 cases where 'install_glyph' succeeded despite 'runtime_ready' being present and no explicit prerequisite check, suggesting potential missing dependencies or unobserved conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, processing_completed (evidence: CU12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in CU12-R01 and CU12-R06 suggest uncertainty about prerequisite validation when layout_ready is installed without explicit dependency checks.
- The presence of runtime_ready in starting_stock may not universally enable layout_ready installation, as evidenced by varying feedback scores across work orders.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' and 'pdf_ready' not in available_outputs, candidate_void (evidence: CU12-002)
- When required_output != 'pdf_ready' and 'pdf_ready' not in available_outputs, processing_completed (evidence: CU12-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_pdf when required_output is 'pdf_ready' and 'pdf_ready' is absent, but the work_order_id differs between cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs, install_preview produces 'preview_ready' and adds it to available_outputs; submission is valid if 'preview_ready' is present (evidence: CU12-011)
- When required_output != 'preview_ready' or 'preview_ready' in available_outputs, install_preview results in 'candidate_void' due to missing prerequisites or invalid state (evidence: CU12-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_preview when required_output is 'preview_ready' but 'preview_ready' is not in available_outputs (CU12-003: candidate_void vs. CU12-011: processing_completed).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs and work_units >= 1, candidate_void (evidence: CU12-004, CU12-012)
- When required_output == 'print_ready' and 'print_ready' not in available_outputs and work_units < 1, processing_completed (evidence: CU12-004, CU12-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_print when required_output is 'print_ready' and 'print_ready' is not in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain 'raster_ready' and required_output is 'raster_ready', add 'raster_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU12-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs contains no 'runtime_ready' and work_units >= 1 and remaining_calls >= 1, Add 'runtime_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU12-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'runtime_ready' and 'font_ready' and 'glyph_ready' and work_units >= 1, add 'screen_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU12-015)
- When available_outputs does not contain 'runtime_ready' or 'font_ready' or 'glyph_ready' or work_units < 1, set candidate_voided to true, set work_order_ended to true, no changes to available_outputs (evidence: CU12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_screen' depend on whether 'runtime_ready' and other components are present in available_outputs, which varies by pre-action state. The rule distinguishes based on explicit component presence but cannot resolve ambiguity about hidden dependencies mentioned in bucket CU12-005.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, Install the locked Text component. Add 'text_ready' to available_outputs. Decrease work_units by 1. Decrease remaining_calls by 1. Set operation_status to 'processing_completed'. (evidence: CU12-016)

The effect is unknown when no single branch applies.
