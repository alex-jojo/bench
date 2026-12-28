# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not include 'export_ready' and required_output is 'export_ready', Add 'export_ready' to available_outputs, decrement remaining_calls and work_units by 1. Installation succeeds. (evidence: CU11-006)
- When available_outputs includes 'export_ready' and required_output is 'export_ready', Installation succeeds without changes to available_outputs, remaining_calls, or work_units. (evidence: CU11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between CU11-001 and CU11-006 on 'install_export' outcomes when 'export_ready' is absent in starting_stock. Training data shows conflicting results (candidate_void vs processing_completed) for identical inputs, but no further evidence resolves this discrepancy.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and required_output is not already present in available_outputs, Add 'font_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1. The action is successful and results in 'processing_completed' status. (evidence: CU11-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and 'runtime_ready' is present, Add 'glyph_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, mark operation as processing_completed (evidence: CU11-008)
- When available_outputs contains 'glyph_ready', Void the image and mark operation as irreversible_failure (evidence: CU11-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains 'layout_ready' and required_output is 'layout_ready' and all other required_outputs are present, submit_installation is executed, and the work_order is marked as ended with publication_accepted (evidence: CU11-009)
- When available_outputs contains 'layout_ready' and required_output is not 'layout_ready' but all required_outputs are present, submit_installation is executed, and the work_order is marked as ended with publication_accepted (evidence: CU11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in CU11-R01 and CU11-R06 where 'publication_rejected' occurred despite 'layout_ready' being added, indicating potential missing prerequisites or invalid state transitions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' and 'pdf_ready' not in available_outputs, candidate_voided = true; work_units -= 1; remaining_calls -= 1 (evidence: CU11-002)
- When required_output != 'pdf_ready' or 'pdf_ready' in available_outputs, available_outputs += ['pdf_ready']; work_units -= 1; remaining_calls -= 1 (evidence: CU11-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in CU11-002 and CU11-010 when required_output is 'pdf_ready' but available_outputs differ.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output in available_outputs and required_output not in starting_stock, add required_output to available_outputs; decrement work_units by 1, remaining_calls by 1; set candidate_voided to false (evidence: CU11-011)
- When required_output not in available_outputs, set candidate_voided to true; decrement remaining_calls by 1; set work_order_ended to true (evidence: CU11-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not contain 'print_ready', candidate_void (evidence: CU11-004)
- When available_outputs contains 'print_ready', processing_completed (evidence: CU11-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_print' when 'print_ready' is not in available_outputs: one case voids the install, another succeeds. The rule must account for both possibilities, but the training data does not resolve the exact conditions under which the install succeeds or fails when 'print_ready' is absent.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'font_ready', 'glyph_ready', and 'runtime_ready' and 'raster_ready' is not in available_outputs, Add 'raster_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1, set operation_status to 'processing_completed' (evidence: CU11-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When action == 'install_runtime' and arguments.work_order_id == opening.initial.work_order_id and 'runtime_ready' not in available_outputs, processing_completed (evidence: CU11-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'font_ready', 'glyph_ready', 'layout_ready', 'pdf_ready', and 'runtime_ready', processing_completed, added 'screen_ready' to available_outputs (evidence: CU11-015)
- When available_outputs lacks 'layout_ready' or 'pdf_ready', candidate_void, missing prerequisites for 'screen_ready' (evidence: CU11-005)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'layout_ready' and 'pdf_ready' are required prerequisites for 'screen_ready' beyond 'font_ready', 'glyph_ready', and 'runtime_ready'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When text_ready not in before_outputs and no prerequisite conflicts, add text_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU11-016)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty in case CU11-R13 where text_ready was added despite starting_stock indicating no ready components, suggesting possible system oversight.
