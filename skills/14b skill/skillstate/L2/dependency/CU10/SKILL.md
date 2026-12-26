# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When required_output == 'export_ready' && 'export_ready' not in available_outputs && 'pdf_ready' in available_outputs && 'raster_ready' in available_outputs, processing_completed, added: 'export_ready', remaining_calls -= 1, work_units -= 1 (evidence: CU10-006)
- When required_output != 'export_ready', candidate_void, work_order_ended = true, remaining_calls -= 1, work_units -= 1 (evidence: CU10-001)

The effect is unknown when no single branch applies.

### Unresolved

- The exact prerequisites for install_export success (e.g., presence of 'pdf_ready' and 'raster_ready') are inferred from limited data and may not be universally applicable. Additional cases are needed to confirm these conditions.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs does not contain 'font_ready', adds 'font_ready' to available_outputs, decreases work_units and remaining_calls by 1, and records operation_status as processing_completed (evidence: CU10-007)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs does not contain glyph_ready and work_order_ended is false and candidate_voided is false, available_outputs adds glyph_ready, remaining_calls decreases by 1, work_units decreases by 1 (evidence: CU10-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain layout_ready and work_units ≥ 1 and remaining_calls ≥ 1, add layout_ready to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU10-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs contains "raster_ready", Adds "pdf_ready" to available_outputs. Decrements work_units by 1 and remaining_calls by 1. No other state changes. (evidence: CU10-010)
- When available_outputs does not contain "raster_ready", Sets candidate_voided to true and work_order_ended to true. Decrements work_units by 1 and remaining_calls by 1. No outputs added. (evidence: CU10-002)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs contains font_ready, glyph_ready, layout_ready, runtime_ready, and screen_ready, preview_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1, and operation_status is processing_completed (evidence: CU10-011)
- When available_outputs lacks font_ready, glyph_ready, layout_ready, runtime_ready, or screen_ready, operation_status is candidate_void, work_units decreases by 1, remaining_calls decreases by 1, and work_order_ended becomes true (evidence: CU10-003)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not contain print_ready, install_print adds print_ready to available_outputs and consumes 1 work unit and 1 remaining call (evidence: CU10-012)
- When available_outputs does not contain print_ready and work_units >= 1, install_print may fail with candidate_void despite print_ready being absent (evidence: CU10-004)

The effect is unknown when no single branch applies.

### Unresolved

- The success of install_print cannot be reliably predicted solely by the presence or absence of print_ready in available_outputs. Counterexamples show install_print may fail even when print_ready is absent (CU10-004) and may succeed when print_ready is absent (CU10-012). Other factors like work_units, remaining_calls, or unobserved prerequisites may influence the outcome, but no definitive pattern is established in the evidence.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When available_outputs does not contain 'raster_ready' and work_units ≥ 1, Adds 'raster_ready' to available_outputs, reduces remaining_calls and work_units by 1 (evidence: CU10-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When available_outputs == [] && required_output != 'runtime_ready', added: ['runtime_ready'], submission accepted regardless of required_output mismatch (evidence: CU10-014)

The effect is unknown when no single branch applies.

### Unresolved

- The submission acceptance when required_output != 'runtime_ready' may indicate a system flaw or implicit dependency not specified in the environment rules.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs does not include screen_ready and required_output is screen_ready, screen_ready is added to available_outputs, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU10-015)
- When available_outputs does not include screen_ready and required_output is not screen_ready, candidate_voided becomes true, work_units decreases by 1, remaining_calls decreases by 1 (evidence: CU10-005)

The effect is unknown when no single branch applies.

### Unresolved

- When install_screen is called with screen_ready not in available_outputs, the outcome depends on factors not captured in the training data, such as implicit prerequisites or work_order-specific conditions. The same pre-action state (screen_ready absent) resulted in both processing_completed and candidate_void in different cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When available_outputs does not include text_ready and required_output is text_ready, Adds text_ready to available_outputs, decreases remaining_calls and work_units by 1. Submit_installation succeeds when required_output matches installed component. (evidence: CU10-016)

The effect is unknown when no single branch applies.

### Unresolved

- The absence of text_ready in initial states is inferred from successful additions but not explicitly confirmed across all cases. Some buckets (e.g., S11, S12) required text_ready, implying its absence, but others (e.g., S2, S6) had no explicit mention of text_ready in starting_stock. Uncertainty remains whether text_ready was always absent or if installations could proceed even with prior presence (which would contradict the hypothesis).
