# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output != 'export_ready' and 'export_ready' not in before_outputs, candidate_void (evidence: CU05-001)
- When required_output == 'export_ready' and 'export_ready' not in before_outputs, processing_completed (evidence: CU05-005)

The effect is unknown when no single branch applies.

### Unresolved

- The exact missing prerequisite for 'candidate_void' outcomes remains unresolved, as the training data does not specify which component is missing despite 'runtime_ready' being present in both failed cases.
- The success of 'processing_completed' in CU05-R01 is not fully explained by the available_outputs, as 'export_ready' was not present before the install but the action succeeded without clear prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When font_ready not in available_outputs, add font_ready to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU05-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When release_candidates > 0, add 'glyph_ready' to available_outputs; decrement work_units by 1 (evidence: CU05-007)
- When release_candidates == 0, operation voided; no changes to available_outputs or work_units (evidence: CU05-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in CU05-007 suggests 'runtime_ready' presence may influence installation outcomes, but skill claims it is not a prerequisite. Resolved by observed outcomes where 'runtime_ready' coexists with 'glyph_ready' in all cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, Add 'layout_ready' to available_outputs; decrease remaining_calls and work_units by 1; mark operation as processing_completed. Submit when all required outputs are ready. (evidence: CU05-008)

The effect is unknown when no single branch applies.

### Unresolved

- One case (CU05-R16) showed a null prediction for install_layout, suggesting potential edge conditions not fully captured by the rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs does not contain 'pdf_ready' and 'font_ready' is present, Add 'pdf_ready' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and submit_installation if all required_output is ready (evidence: CU05-009)
- When available_outputs contains 'pdf_ready' or 'font_ready' is absent, Operation fails with 'candidate_void' status (evidence: CU05-002)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty exists regarding the necessity of 'font_ready' as a direct prerequisite when 'pdf_ready' is not present in available_outputs, as evidenced by conflicting outcomes in CU05-R04 and CU05-R01.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'preview_ready' and required_output is 'preview_ready', processing_completed, added 'preview_ready' to available_outputs, reduced remaining_calls by 1, reduced work_units by 1 (evidence: CU05-010)
- When available_outputs does not contain 'preview_ready' and required_output is 'preview_ready', candidate_void, voided candidate due to missing prerequisites, reduced remaining_calls by 1, reduced work_units by 1 (evidence: CU05-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs contains ['font_ready', 'glyph_ready', 'raster_ready', 'runtime_ready', 'text_ready'] and work_units >= 1, add 'print_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; set operation_status to 'processing_completed' (evidence: CU05-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When raster_ready not in available_outputs, add raster_ready to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: CU05-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output not in available_outputs and work_units > 0, Add 'runtime_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU05-013)

The effect is unknown when no single branch applies.

### Unresolved

- The contradiction in PDF and Print cases regarding processing_completed statuses remains unresolved due to insufficient data to confirm system anomalies or incomplete records.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When required_output == 'screen_ready' and 'screen_ready' not in available_outputs, add 'screen_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1 (evidence: CU05-014)
- When required_output == 'screen_ready' and 'screen_ready' in available_outputs, no change; submission accepted (evidence: CU05-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_screen with required_output 'screen_ready' when 'screen_ready' is not in available_outputs: one case resulted in 'candidate_void', another in 'processing_completed'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and available_outputs contains 'font_ready' and 'glyph_ready' and 'runtime_ready', add 'text_ready' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: CU05-015)

The effect is unknown when no single branch applies.
