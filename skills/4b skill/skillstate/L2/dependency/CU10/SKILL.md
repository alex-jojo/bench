# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not contain 'export_ready', candidate_void (evidence: CU10-001)
- When available_outputs contains 'export_ready', processing_completed (evidence: CU10-006)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and required_output is 'font_ready' and work_units >= 1 and remaining_calls >= 1, add 'font_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; status: processing_completed (evidence: CU10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and required_output is not 'glyph_ready', add 'glyph_ready' to available_outputs, decrement remaining_calls by 1, consume 1 work_unit, status 'processing_completed' (evidence: CU10-008)
- When available_outputs contains 'runtime_ready' and required_output is 'glyph_ready', add 'glyph_ready' to available_outputs, decrement remaining_calls by 1, consume 1 work_unit, status 'processing_completed' (evidence: CU10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and 'layout_ready' not in available_outputs, add 'layout_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1 (evidence: CU10-009)

The effect is unknown when no single branch applies.

### Unresolved

- Submission acceptance after install_layout depends on factors not captured in evidence (e.g., missing prerequisites, resource limits).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output == 'pdf_ready' AND 'pdf_ready' IN available_outputs, state changes: work_units -= 1, remaining_calls -= 1; available_outputs += 'pdf_ready'; operation_status = 'processing_completed' (evidence: CU10-010)
- When required_output == 'pdf_ready' AND 'pdf_ready' NOT IN available_outputs, state changes: candidate_voided = true; operation_status = 'candidate_void'; work_units remains unchanged; remaining_calls remains unchanged (evidence: CU10-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_pdf in work orders with overlapping required_output and available_outputs states (S1/S2/S3 vs S4/S5).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs does not include 'preview_ready' and 'preview_ready' is required_output, operation_status: candidate_void, work_units: -1, remaining_calls: -1, candidate_voided: true (evidence: CU10-003)
- When available_outputs does not include 'preview_ready' and 'preview_ready' is not required_output, operation_status: processing_completed, available_outputs: added 'preview_ready', work_units: -1, remaining_calls: -1 (evidence: CU10-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes in CU10-003 (candidate_void) and CU10-011 (processing_completed) for install_preview when required_output is 'preview_ready' but available_outputs differ.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'font_ready' not in available_outputs or 'glyph_ready' not in available_outputs or 'layout_ready' not in available_outputs or 'text_ready' not in available_outputs, status: candidate_void; reason: missing_prerequisites; action: void_candidate (evidence: CU10-004)
- When required_output == 'print_ready' and 'font_ready' in available_outputs and 'glyph_ready' in available_outputs and 'layout_ready' in available_outputs and 'text_ready' in available_outputs, status: processing_completed; action: install_print; added: ['print_ready']; removed: []; work_units: -1; remaining_calls: -1 (evidence: CU10-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes between CU10-004 and CU10-012 resolved by prerequisite presence in available_outputs

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs contains none of [raster_ready] and required_output is any of [export_ready, pdf_ready, print_ready, raster_ready], add raster_ready to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; set operation_status to processing_completed (evidence: CU10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and required_output is not in available_outputs, add 'runtime_ready' to available_outputs; decrement remaining_calls by 1; decrement work_units by 1; mark operation_status as processing_completed (evidence: CU10-014)

The effect is unknown when no single branch applies.

### Unresolved

- The one case where install_runtime resulted in publication_rejected (bucket CU10-014) remains unexplained despite contradicting observations. No counterexamples or feedback clarify this outcome.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'screen_ready', add 'screen_ready' to available_outputs, decrement work_units and remaining_calls by 1, mark operation as processing_completed (evidence: CU10-015)
- When available_outputs does not contain 'screen_ready', mark operation as candidate_void, decrement work_units and remaining_calls by 1, mark work_order_ended as true (evidence: CU10-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether 'screen_ready' presence is strictly prerequisite or context-dependent (e.g., post-action additions)
- Uncertainty about factors beyond pre-call inventory affecting install_screen success

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and available_outputs do not contain 'text_ready', add 'text_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; mark operation as processing_completed (evidence: CU10-016)

The effect is unknown when no single branch applies.
