---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: 1) expand_period, 2) load_dictionary, 3) expand_account, 4) index_accounts, 5) expand_store, 6) map_lines, 7) publish. Verify each operation's output before proceeding. Check that mapped_rows is produced before publication.

**Validation Checks**
- Confirm target and available resources (base_worksheet, account_index, dictionary_attached)
- Ensure period_expanded and account_expanded are present before indexing
- Validate store_expanded exists before map_lines
- Confirm account_index and mapped_rows exist before aggregation
- Ensure store_totals matches target delivery requirements

DO NOT reapply already completed operations (e.g., expand_account if account_expanded is already present). Validate available_outputs match required_output (mapped_rows) before publication. Always inspect initial state to verify base_worksheet and dictionary_attached are present.

Resource efficiency: Use minimal operations. Only perform necessary processing steps. Validate output counts (e.g., mapped_rows must match source_rows).
