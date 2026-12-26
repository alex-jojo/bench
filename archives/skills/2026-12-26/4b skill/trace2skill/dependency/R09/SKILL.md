---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Required Tool Sequence
Use index_accounts first to build the account index, then load_dictionary to attach the account dictionary, followed by map_lines for reporting lines, and finally aggregate to produce store_totals. This sequence ensures prerequisite outputs are available for subsequent steps.

### Preprocessing Checks
- Confirm account_index and dictionary_attached exist before expanding groups.
- Use inspect to validate outputs after index_accounts and load_dictionary.
- Expand account/period groups only when necessary to ensure proper mapping.

### Validation Checkpoints
- Confirm `inspect` shows all required outputs before proceeding.
- Avoid expanding unused groups (e.g., `store_expanded` if not needed).
- Perform exactly three expansions (store, period, account) and one publication.
- Load the account dictionary first, then expand account groups before applying mapping operations.


### Output Reuse & Expansion
Always check the available_outputs list before performing expansions. The base worksheet already contains supplier batch data; avoid redundant operations unless explicitly required. Expand groups in sequence: store → period → account to unlock required data fields.

### Publication Rules
Publish immediately after achieving the required output (e.g., when store_totals is generated). Verify output matches target schema before publishing. Skip inspections unless explicitly required by the current worksheet state and target.


## Workflow Patterns

### Tool Order
Follow the sequence in listed_tool_order to ensure dependencies are resolved.

### Output Reuse
Use account_index, dictionary_attached, and store_expanded when available.

### Verification
Check for mapped_rows and store_totals at each step before publishing.