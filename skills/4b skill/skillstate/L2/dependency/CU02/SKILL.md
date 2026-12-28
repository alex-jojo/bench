# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs contains 'export_ready' and work_units >= 4, processing_completed (evidence: CU02-006)
- When available_outputs does not contain 'export_ready' and work_units >= 4, candidate_void (evidence: CU02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_export' when 'export_ready' is absent: one case resulted in 'candidate_void', another in 'processing_completed'. The presence of 'export_ready' in available_outputs is not consistently a prerequisite for the action, leading to uncertainty about its role in the installation's success.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready', Add 'font_ready' to available_outputs, decrement remaining_calls by 1, and reduce work_units by 1. This action is valid when 'font_ready' is not already present, as evidenced by 14 cases where the component was installed across 14 work orders with varying starting_stock conditions. (evidence: CU02-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs and 'runtime_ready' in available_outputs, add 'glyph_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; mark operation_status as 'processing_completed' (evidence: CU02-008)
- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs and 'runtime_ready' not in available_outputs, add 'glyph_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; mark operation_status as 'processing_completed' (evidence: CU02-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting submission outcomes when 'runtime_ready' is already present, suggesting dependencies beyond 'glyph_ready' installation.
- Uncertainty about whether 'runtime_ready' presence affects Glyph installation validity in some cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready' and required_output is 'layout_ready', adds 'layout_ready' to available_outputs, reduces remaining_calls by 1, reduces work_units by 1, and allows submission_installation if all required_outputs are ready (evidence: CU02-009)
- When available_outputs contains 'layout_ready' and required_output is 'layout_ready', no change to available_outputs, remaining_calls, or work_units; submission_installation is allowed if all required_outputs are ready (evidence: CU02-009)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'layout_ready' is a prerequisite for submission in all cases, despite some work orders starting with 'runtime_ready' in available_outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs does not contain 'pdf_ready' before the call, candidate_voided: true, work_order_ended: true, work_units: -1, remaining_calls: -1 (evidence: CU02-002)
- When available_outputs contains 'pdf_ready' before the call, available_outputs added 'pdf_ready', work_units: -1, remaining_calls: -1 (evidence: CU02-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict in CU02-002 between attributed failure causes (missing font_ready vs. missing pdf_ready) remains unresolved due to inconsistent evidence across cases and counterexamples.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and component == 'Preview', add 'preview_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: CU02-011)
- When required_output != 'preview_ready' or component != 'Preview', operation_status: candidate_void; no changes to state (evidence: CU02-003)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about hidden prerequisites for Preview when required_output matches the component.
- Discrepancy between required_output alignment and explicit prerequisite listings in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs, candidate_void (evidence: CU02-004)
- When required_output == 'print_ready' and 'print_ready' in available_outputs, processing_completed (evidence: CU02-012)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'print_ready' in available_outputs is sufficient to guarantee processing_completed without missing prerequisites, as per O2's starting_stock (no ready components) and O1's starting_stock (runtime_ready present).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs and work_order_id matches opening.initial.work_order_id, add 'raster_ready' to available_outputs; decrement remaining_calls and work_units by 1; set operation_status to 'processing_completed' (evidence: CU02-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and work_units >= 1, add 'runtime_ready' to available_outputs, decrease remaining_calls by 1, decrease work_units by 1 (evidence: CU02-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output != 'screen_ready' and 'screen_ready' not in available_outputs and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'layout_ready' in available_outputs, produces screen_ready, reduces work_units by 1, reduces remaining_calls by 1, adds 'screen_ready' to available_outputs (evidence: CU02-015)
- When required_output == 'screen_ready' and 'screen_ready' not in available_outputs and 'font_ready' not in available_outputs or 'glyph_ready' not in available_outputs or 'layout_ready' not in available_outputs, operation_status: candidate_void, no changes to state (evidence: CU02-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_screen' on work_order_id 'CU02-R11' (required_output: 'preview_ready') where 'screen_ready' was added to available_outputs after submission, suggesting system-level anomalies in tracking required_output vs actual outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When text_ready not in available_outputs, add text_ready to available_outputs, subtract 1 from work_units, subtract 1 from remaining_calls (evidence: CU02-016)

The effect is unknown when no single branch applies.

### Unresolved

- Two cases in bucket CU02-016 show conflicting outcomes (publication_rejected vs processing_completed) for install_text when text_ready was absent pre-installation.
