# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' and available_outputs_before_action not contains 'export_ready' and starting_stock contains 'runtime_ready', candidate_void (evidence: CU03-001)
- When required_output == 'export_ready' and available_outputs_before_action not contains 'export_ready' and starting_stock is empty, processing_completed (evidence: CU03-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready' and 'font_ready' is not in required_output, Add 'font_ready' to available_outputs, consume 1 work unit, reduce remaining_calls by 1. If 'font_ready' is already in available_outputs, this action has no effect. (evidence: CU03-006)

The effect is unknown when no single branch applies.

### Unresolved

- The single contradiction in the 'install_font' skill (candidate_void prediction vs. processing_completed outcome) remains unexplained but does not invalidate the general pattern of reliable installation.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and 'glyph_ready' is not already present, Add 'glyph_ready' to available_outputs, consume 1 work unit, and mark the installation as processing_completed (evidence: CU03-007)
- When available_outputs contains 'runtime_ready' and 'glyph_ready' is already present, No change to available_outputs or work_units; installation is processed but no new outputs are added (evidence: CU03-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting submission outcomes (publication_accepted vs. publication_rejected) for work_orders with 'glyph_ready' in available_outputs, despite consistent installation of 'glyph_ready'.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When required_output == 'layout_ready' and available_outputs does not contain 'layout_ready' and release_candidates > 0 and work_units > 0, add 'layout_ready' to available_outputs; decrement release_candidates by 1; decrement work_units by 1 (evidence: CU03-008)
- When required_output == 'layout_ready' and available_outputs contains 'layout_ready' and release_candidates > 0 and work_units > 0, add 'layout_ready' to available_outputs; decrement release_candidates by 1; decrement work_units by 1 (evidence: CU03-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects between R1 branches when 'layout_ready' is already present, but evidence shows consistent success across all cases. The rule assumes resource availability overrides pre-existing outputs.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When required_output not in available_outputs, produces pdf_ready, consumes 1 work_unit, adds pdf_ready to available_outputs (evidence: CU03-009)
- When required_output in available_outputs, fails with candidate_void, no changes to state (evidence: CU03-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When required_output not in available_outputs, candidate_void, work_units -= 1, remaining_calls -= 1, candidate_voided = true (evidence: CU03-003)
- When required_output in available_outputs, processing_completed, available_outputs += required_output, work_units -= 1, remaining_calls -= 1 (evidence: CU03-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_preview when required_output is present but other dependencies may exist (e.g., indirect prerequisites not verified).

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When required_output == 'print_ready' and 'print_ready' not in available_outputs, added: {'print_ready'}, delta: {'work_units': -1, 'remaining_calls': -1}, changes: {'available_outputs': ['print_ready'], 'work_units': 7 -> 6, 'remaining_calls': 9 -> 8} (evidence: CU03-011)
- When required_output == 'print_ready' and 'print_ready' in available_outputs, status: 'processing_completed', delta: {'work_units': -1, 'remaining_calls': -1}, changes: {'available_outputs': ['print_ready'], 'work_units': 8 -> 7, 'remaining_calls': 10 -> 9} (evidence: CU03-011)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output == 'raster_ready' and 'raster_ready' not in available_outputs and work_units >= 1 and remaining_calls >= 1, Add 'raster_ready' to available_outputs; decrease work_units by 1; decrease remaining_calls by 1; status: processing_completed (evidence: CU03-012)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs is empty and remaining_calls >= 1 and work_units >= 1, add runtime_ready to available_outputs; decrease remaining_calls by 1; decrease work_units by 1; set operation_status to processing_completed (evidence: CU03-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'runtime_ready' and 'font_ready' and 'glyph_ready' and 'raster_ready' and required_output is not present, produces 'screen_ready', reduces work_units by 1, decreases remaining_calls by 1, adds 'screen_ready' to available_outputs (evidence: CU03-014)
- When available_outputs contains 'runtime_ready' and 'font_ready' and 'glyph_ready' but not 'raster_ready' and required_output is not present, operation_status 'candidate_void' (missing_processing_prerequisite), no changes to available_outputs (evidence: CU03-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for install_screen: one case succeeds with 'screen_ready' added, another fails with 'candidate_void' despite 'runtime_ready' present. The presence of 'raster_ready' in the successful case suggests an unobserved prerequisite, but no explicit rule links 'raster_ready' to 'screen_ready' installation. The skill's validity is partially supported but contradicted by a counterexample.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and work_units >= 1, add 'text_ready' to available_outputs; work_units -= 1; remaining_calls -= 1; if all required_outputs are present, submit_installation is allowed (evidence: CU03-015)

The effect is unknown when no single branch applies.
