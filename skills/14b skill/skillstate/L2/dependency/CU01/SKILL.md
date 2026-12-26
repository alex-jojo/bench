# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' && available_outputs contains 'font_ready' && available_outputs contains 'glyph_ready' && available_outputs contains 'layout_ready' && available_outputs contains 'pdf_ready' && available_outputs contains 'runtime_ready' && available_outputs contains 'text_ready', available_outputs adds 'export_ready'; work_units decreases by 1; remaining_calls decreases by 1; work_order_ended remains false; candidate_voided remains false (evidence: CU01-005)
- When required_output == 'export_ready' && available_outputs does not contain 'font_ready' || available_outputs does not contain 'glyph_ready' || available_outputs does not contain 'layout_ready' || available_outputs does not contain 'pdf_ready' || available_outputs does not contain 'runtime_ready' || available_outputs does not contain 'text_ready', work_order_ended becomes true; candidate_voided becomes true; work_units decreases by 1; remaining_calls decreases by 1; available_outputs remains unchanged (evidence: CU01-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact set of prerequisites for install_export is unclear. While CU01-005 shows success with font_ready, glyph_ready, layout_ready, pdf_ready, runtime_ready, and text_ready, CU01-001 fails with subsets of these components. The missing prerequisite(s) may not be explicitly listed in available_outputs, leading to uncertainty about which specific components are required beyond the presence of runtime_ready.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and remaining_calls ≥ 1 and work_units ≥ 1, Adds 'font_ready' to available_outputs, decreases remaining_calls by 1, and decreases work_units by 1 (evidence: CU01-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When required_output == 'glyph_ready' && available_outputs does not contain 'glyph_ready' && work_units >= 1 && remaining_calls >= 1, available_outputs adds 'glyph_ready', remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU01-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs contains font_ready, glyph_ready, runtime_ready, text_ready and does not contain layout_ready, add layout_ready to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU01-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' && available_outputs contains 'layout_ready' && available_outputs contains 'export_ready', available_outputs adds 'pdf_ready'; work_units decreases by 1; remaining_calls decreases by 1; operation_status is 'processing_completed' (evidence: CU01-009)
- When required_output == 'pdf_ready' && !(available_outputs contains 'layout_ready' || available_outputs contains 'export_ready')), candidate_voided becomes true; work_order_ended becomes true; work_units decreases by 1; remaining_calls decreases by 1; operation_status is 'candidate_void' (evidence: CU01-002)

The effect is unknown when no single branch applies.

### Unresolved

- In cases where 'pdf_ready' is not the required_output, the effect of 'install_pdf' is not fully determined by the provided data. The success of 'install_pdf' may depend on whether other components (like 'export_ready') are required for the target output, but this relationship is not explicitly clarified in the training examples.
- The exact set of prerequisites for 'pdf_ready' is not consistently defined across all buckets. While 'layout_ready' and 'export_ready' are mentioned in some contexts, other buckets show 'install_pdf' succeeding without these components when 'pdf_ready' is the direct target.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains 'screen_ready', 'runtime_ready', and 'glyph_ready', adds 'preview_ready' to available_outputs, consumes 1 remaining_call and 1 work_unit (evidence: CU01-010)
- When available_outputs does not contain 'screen_ready', 'runtime_ready', or 'glyph_ready', operation_status becomes 'candidate_void', consumes 1 remaining_call and 1 work_unit (evidence: CU01-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' && 'print_ready' not in available_outputs, add 'print_ready' to available_outputs, decrement remaining_calls by 1, decrement work_units by 1 (evidence: CU01-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains 'runtime_ready', Adds 'raster_ready' to available_outputs, decreases work_units by 1, decreases remaining_calls by 1 (evidence: CU01-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs == [], available_outputs becomes ["runtime_ready"], remaining_calls decreases by 1, work_units decreases by 1, operation_status is processing_completed (evidence: CU01-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'runtime_ready' and required_output is 'screen_ready', adds 'screen_ready' to available_outputs, consumes 1 work_unit and 1 remaining_call, does not end the work_order (evidence: CU01-014)
- When available_outputs contains 'runtime_ready' and required_output is 'screen_ready' and (available_outputs contains 'raster_ready' or available_outputs contains 'glyph_ready'), results in 'candidate_void', ends the work_order, reduces work_units by 1 and remaining_calls by 1 (evidence: CU01-004)

The effect is unknown when no single branch applies.

### Unresolved

- The exact missing prerequisite for install_screen when it results in candidate_void remains unresolved despite runtime_ready being present in available_outputs.
- The condition distinguishing successful install_screen attempts from candidate_void cases is not fully determined by the available evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' && 'text_ready' not in available_outputs, available_outputs += ['text_ready'], work_units -= 1, remaining_calls -= 1 (evidence: CU01-015)

The effect is unknown when no single branch applies.

### Unresolved

- The skill mentions a possible submission tool issue where 'publication_rejected' occurred despite 'processing_completed', but no such case is present in the provided case_outcomes. This discrepancy suggests uncertainty about submission tool behavior in edge cases not covered by the training data.
