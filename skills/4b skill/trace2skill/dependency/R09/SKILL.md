---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: expand_store → expand_period → expand_account → load_dictionary → map_lines → aggregate → publish. Validate outputs: store_expanded, period_expanded, account_expanded, dictionary_attached, mapped_rows, store_totals before publishing.

Check initial state contains base_worksheet, source_rows, and account_expanded before starting processing.

Validate outputs after each step: check store_expanded exists before period_expanded, verify dictionary_attached before mapping, confirm mapped_rows before aggregation, and ensure store_totals before publication.

**Critical Rule**: Do not reapply operations already performed by the supplier or during this order. This voids the candidate and ends the order.

**Prerequisite Checks**: - Always inspect available outputs before calling `load_dictionary`
- Confirm `dictionary_attached` is present before execution
- Follow tool order: `load_dictionary` must precede account/period expansions

**Validation Checkpoints**: - Inspect available_outputs before selecting tools
- Ensure mapped_rows exists before calling aggregate
- Confirm store_totals is valid before publishing
- Do not publish until all required outputs (dictionary_attached, store_totals) are confirmed
