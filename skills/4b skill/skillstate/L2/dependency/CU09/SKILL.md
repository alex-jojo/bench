# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' and 'export_ready' not in available_outputs, processing_completed (evidence: CU09-007)
- When required_output == 'export_ready' and 'export_ready' in available_outputs, candidate_void (evidence: CU09-001)

The effect is unknown when no single branch applies.

### Unresolved

- The installation of 'export_ready' in work_order O1 (CU09-R02) failed despite the required_output being 'export_ready' and 'export_ready' not being present in available_outputs, conflicting with the rule that allows installation when 'export_ready' is missing.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When required_output == 'font_ready' and 'font_ready' not in available_outputs and work_units >= 1, add 'font_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: CU09-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain 'glyph_ready' and work_units >= 1 and remaining_calls >= 1, add 'glyph_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: CU09-009)

The effect is unknown when no single branch applies.

### Unresolved

- install_glyph may fail in 3 cases where predictions were unresolved (null)

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, Add 'layout_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; mark operation as processing_completed (evidence: CU09-010)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains 'font_ready' and release_candidates >= 1 and work_units >= 1, add 'pdf_ready' to available_outputs; decrement release_candidates by 1, work_units by 1; remaining_calls decreases by 1 (evidence: CU09-011)
- When available_outputs does not contain 'font_ready' or release_candidates < 1 or work_units < 1, set operation_status to 'candidate_void'; remaining_calls decreases by 1; work_units decreases by 1 (evidence: CU09-002)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'candidate_void' in CU09-002 reflects a failed installation or a temporary state before submission.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs does not include 'preview_ready' and work_units >= 5, adds 'preview_ready' to available_outputs, reduces remaining_calls by 1, reduces work_units by 1, and marks operation as processing_completed (evidence: CU09-012)
- When available_outputs does not include 'preview_ready' and work_units < 5, marks candidate_void, reduces remaining_calls by 1, reduces work_units by 1, and sets candidate_voided to true (evidence: CU09-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_preview depend on starting_stock and work_units, but no single pre-action fact distinguishes the two cases conclusively.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include 'print_ready', candidate_void (evidence: CU09-004)
- When available_outputs includes 'print_ready', processing_completed (evidence: CU09-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_print when 'print_ready' is not in available_outputs: one case fails (CU09-004) and another succeeds (CU09-013). The difference lies in starting_stock (O1/O2 have runtime_ready, O3 has no outputs). The rule must distinguish based on pre-call state, but the training evidence does not resolve this ambiguity.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output not in available_outputs and work_units >= 1, added: [required_output], removed: [], work_units: -1, remaining_calls: -1, candidate_voided: false (evidence: CU09-014)
- When required_output not in available_outputs and work_units < 1, no change, candidate_voided: true (evidence: CU09-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_raster when required_output is missing: one case succeeds (CU09-014) and another fails (CU09-005). The difference may relate to work_order-specific prerequisites not captured in the training data.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output == 'runtime_ready' and 'runtime_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, add 'runtime_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; submit_installation if all required_outputs are ready (evidence: CU09-015)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output == 'screen_ready' and 'screen_ready' not in before_outputs, candidate_void (evidence: CU09-006)
- When required_output != 'screen_ready' or 'screen_ready' in before_outputs, processing_completed (evidence: CU09-016)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_screen when required_output is 'screen_ready' and 'screen_ready' is absent in pre-call inventory (CU09-006: candidate_void vs. CU09-016: processing_completed).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When pre-action state has release_candidates ≥1 and work_units ≥1, add 'text_ready' to available_outputs, decrease work_units by 1, decrease remaining_calls by 1 (evidence: CU09-017)

The effect is unknown when no single branch applies.
