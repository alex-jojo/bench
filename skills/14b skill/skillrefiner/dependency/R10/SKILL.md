---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Prerequisite Validation Mandatory** (from negative clusters 100-102): Before applying any operation, use 'inspect' to confirm all required prerequisites are present in available_outputs. This prevents invalid operations like 'aggregate' or 'map_lines' when dependencies are unmet.
2. **Direct Output Generation** (from cluster 0): For deliverables requiring specific outputs (e.g., store_expanded, mapped_rows), directly apply the operation that produces that output (expand_store, map_lines) as the first action, unless dependencies require prior steps.
3. **Minimal Sequence with Reuse** (from cluster 1): Prioritize inspecting available_outputs to avoid redundant operations. Sequence operations to satisfy prerequisites: index_accounts must precede map_lines, and expand_account must precede operations requiring source_rows. Link deliverable requirements to operation chains (e.g., account_index → publish for account-index deliverables, mapped_rows → aggregate → publish for store_totals deliverables).
4. **Bypass Completed Steps** (from cluster 1): If dictionary_attached exists in starting_stock, bypass load_dictionary. If account_index is already present, skip redundant index_accounts.