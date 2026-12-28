# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' and before_outputs contains 'export_ready', operation_status: 'candidate_void', work_units: -1, remaining_calls: -1, candidate_voided: true (evidence: CU07-001)
- When required_output == 'export_ready' and before_outputs does not contain 'export_ready', operation_status: 'processing_completed', available_outputs: added 'export_ready', work_units: -1, remaining_calls: -1 (evidence: CU07-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_export in O1 and O3: one case failed due to missing 'export_ready', another succeeded despite missing 'export_ready'. The resolution depends on whether 'export_ready' is a prerequisite or an output of the installation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains 'glyph_ready' and 'runtime_ready' and required_output is not 'font_ready', add 'font_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: CU07-007)
- When available_outputs contains 'glyph_ready' and 'runtime_ready' and required_output is 'font_ready', add 'font_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1, set operation_status to 'processing_completed' (evidence: CU07-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in O2 and O4 when required_output is 'export_ready' but install_font is performed, leading to inconsistent submission results.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' and 'glyph_ready' not in available_outputs and 'runtime_ready' in starting_stock, add 'glyph_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1 (evidence: CU07-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'runtime_ready' in available_outputs and 'text_ready' in available_outputs, add 'layout_ready' to available_outputs; decrement work_units by 1; decrement remaining_calls by 1; set operation_status to 'processing_completed' (evidence: CU07-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When release_candidates > 0 and required_output not in available_outputs, add 'pdf_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU07-010)
- When release_candidates > 0 and required_output in available_outputs, candidate_void, no changes to state (evidence: CU07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_pdf when required_output is missing: successful in CU07-010 (S4, S5) but voided in CU07-002 (S1, S2, S3). The difference lies in whether the required_output for the work_order is present, but the rule cannot distinguish between work_order-specific requirements and general prerequisites.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output == 'preview_ready' and 'preview_ready' not in available_outputs, add 'preview_ready' to available_outputs; decrement remaining_calls by 1, work_units by 1; set candidate_voided to false (evidence: CU07-011)
- When required_output != 'preview_ready' or 'preview_ready' in available_outputs, set candidate_voided to true; decrement remaining_calls by 1, work_units by 1; set work_order_ended to true (evidence: CU07-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_preview' when required_output is 'preview_ready' but 'preview_ready' is already in available_outputs (O3 vs O1).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not include 'print_ready' and required_output is 'print_ready', add 'print_ready' to available_outputs, reduce remaining_calls by 1, reduce work_units by 1, and mark operation as 'processing_completed' (evidence: CU07-012)
- When available_outputs includes 'print_ready' and required_output is 'print_ready', mark operation as 'candidate_void', end work_order_ended, reduce work_units by 1, and reduce remaining_calls by 1 (evidence: CU07-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_print' when 'print_ready' is missing but required_output is 'print_ready' (CU07-004 vs CU07-012).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs, add 'raster_ready' to available_outputs; decrease remaining_calls by 1; decrease work_units by 1 (evidence: CU07-013)
- When required_output == 'raster_ready' and 'raster_ready' in available_outputs, no change (evidence: CU07-013)

The effect is unknown when no single branch applies.

### Unresolved

- Why the fourth case (CU07-R15) showed a null prediction for 'raster_ready' in starting_stock but still added it successfully.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and remaining_calls == 13 and work_units == 11, add 'runtime_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1. Submit when all required_output items are present in available_outputs. (evidence: CU07-014)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not contain 'screen_ready', add 'screen_ready' to available_outputs; consume 1 work_unit and 1 remaining_call; status: processing_completed (evidence: CU07-015)
- When available_outputs contains 'screen_ready', status: candidate_void; consume 1 work_unit and 1 remaining_call; reason: 'screen_ready' already present (evidence: CU07-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_screen' in CU07-005 and CU07-015: one case failed due to missing prerequisite, another succeeded despite no prerequisites. The rule must distinguish based on pre-call inventory state, not work_order_id.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs; subtract 1 from work_units; subtract 1 from remaining_calls; set operation_status to 'processing_completed' (evidence: CU07-016)

The effect is unknown when no single branch applies.
