# Dependency Skill Library

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_export"}

- When available_outputs does not include 'export_ready' and required_output is 'export_ready', candidate_voided status, reduced work_units by 1, remaining_calls decreased by 1, work_order_ended set to true (evidence: CU08-001)
- When available_outputs does not include 'export_ready' and required_output is 'export_ready' and 'export_ready' is not in starting_stock, added 'export_ready' to available_outputs, processing_completed status, work_units decreased by 1, remaining_calls decreased by 1 (evidence: CU08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting outcomes for 'install_export' when required_output is 'export_ready' and 'export_ready' is not in available_outputs. The same pre-call facts lead to 'candidate_void' and 'processing_completed' in different buckets, indicating uncertainty in the rule's applicability.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_font"}

- When available_outputs contains 'glyph_ready' or 'runtime_ready' (starting_stock) and required_output is 'font_ready', Add 'font_ready' to available_outputs, consume 1 work unit and 1 remaining_call. Operation status is 'processing_completed'. (evidence: CU08-008)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_glyph"}

- When available_outputs contains 'runtime_ready' and work_units >= 11, add 'glyph_ready' to available_outputs, decrement work_units by 1, decrement remaining_calls by 1 (evidence: CU08-009)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_layout"}

- When available_outputs does not contain 'layout_ready', Add 'layout_ready' to available_outputs; consume 1 work_unit; reduce remaining_calls by 1 (evidence: CU08-010)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'runtime_ready' is a prerequisite for 'install_layout' due to conflicting outcomes in training data.
- Indirect dependencies between components remain unverified in edge cases.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_pdf"}

- When available_outputs does not contain 'pdf_ready' and no other prerequisites are missing, add 'pdf_ready' to available_outputs; decrement work_units and remaining_calls; set operation_status to 'processing_completed' (evidence: CU08-011)
- When available_outputs contains 'pdf_ready' and no other prerequisites are missing, candidate_void; no changes to available_outputs; set operation_status to 'candidate_void' (evidence: CU08-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence in CU08-002 and CU08-011 about whether 'pdf_ready' must be present before install_pdf. Observed outcomes show installation succeeds even when 'pdf_ready' is not present, contradicting the 'candidate_void' claim in CU08-002. The correct rule must prioritize observed results over L1 claims.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_preview"}

- When available_outputs does not include 'preview_ready' and required_output is 'preview_ready', candidate_void due to missing_processing_prerequisite. The installation fails if 'preview_ready' is not present in available_outputs and no unlisted prerequisite is met. (evidence: CU08-003)
- When available_outputs includes 'preview_ready' or required_output is met with sufficient work_units (>=1), processing_completed. The installation succeeds if 'preview_ready' is not present and work_units >=1, but conflicts with counterexample where work_units=5 led to voiding. (evidence: CU08-012)

The effect is unknown when no single branch applies.

### Unresolved

- The exact condition for work_units being 'sufficient' during install_preview is unclear due to conflicting outcomes in training data.
- Whether 'screen_ready' or other components act as prerequisites for 'preview_ready' remains unresolved.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_print"}

- When available_outputs does not contain 'print_ready', candidate_void (evidence: CU08-004, CU08-004)
- When available_outputs contains 'print_ready', added: ['print_ready'], consumed: 1 work_unit, 1 remaining_call (evidence: CU08-013)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_raster"}

- When required_output != 'text_ready' and 'raster_ready' not in available_outputs, add 'raster_ready' to available_outputs; reduce work_units by 1; reduce remaining_calls by 1 (evidence: CU08-014)
- When required_output == 'text_ready' and 'raster_ready' not in available_outputs, fail with candidate_void (evidence: CU08-005)

The effect is unknown when no single branch applies.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_runtime"}

- When required_output in [font_ready, glyph_ready, layout_ready, pdf_ready, preview_ready, print_ready, raster_ready, screen_ready, text_ready] and available_outputs == [], added: {runtime_ready}, delta: {remaining_calls: -1, work_units: -1}, operation_status: processing_completed (evidence: CU08-015)

The effect is unknown when no single branch applies.

### Unresolved

- One case in bucket CU08-015 had a null prediction for 'install_runtime', but all other 9 cases showed consistent addition of 'runtime_ready' with processing_completed status. The uncertainty stems from the unverified case, which may involve missing prerequisites or unobserved variables.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_screen"}

- When available_outputs contains 'runtime_ready' and required_output is 'screen_ready', Add 'screen_ready' to available_outputs, reduce work_units by 1, and decrease remaining_calls by 1. If 'screen_ready' is not already present, the installation succeeds; otherwise, it is a no-op. (evidence: CU08-016)
- When available_outputs contains 'runtime_ready' but 'screen_ready' is not in required_output or available_outputs, Installation fails as 'candidate_void' due to missing prerequisite. No changes to state. (evidence: CU08-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between CU08-006 and CU08-016 regarding whether 'runtime_ready' alone is sufficient for 'install_screen' success. The first bucket indicates failure without additional components, while the second shows success with 'runtime_ready' and other outputs. The resolution depends on whether 'runtime_ready' is a direct prerequisite or if other components are implicitly required.

## Action {"arguments":{"work_order_id":{"from":"opening.initial.work_order_id"}},"name":"install_text"}

- When required_output == 'text_ready' and 'text_ready' not in available_outputs, add 'text_ready' to available_outputs, reduce work_units by 1, decrease remaining_calls by 1 (evidence: CU08-017)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about whether 'install_text' is universally required or only applicable to specific work orders (e.g., O19) where 'text_ready' is explicitly required. Evidence lacks clear counterexamples or repeated failures in non-Text cases.
