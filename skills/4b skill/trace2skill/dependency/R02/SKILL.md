---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Tool Usage Rules
- map_lines → requires account_index
- aggregate → produces store_totals
- expand_period/expand_store → required for proper grouping

### Required Workflow
1. Call expand_account to generate account_expanded if required.
2. Use index_accounts to create account_index.
3. Load the account dictionary before mapping lines.
4. Verify account_index exists via inspect before proceeding.
5. Only publish when all required outputs (e.g., store_totals) are present.

### Checkpoints
- Always call index_accounts after account expansion.
- Use inspect to confirm outputs before publishing.
- Avoid premature aggregation until all data is mapped and indexed.

### Output Verification
Always verify the final output requirement before applying transformation tools. Check available_outputs after each step to ensure required outputs like 'source_rows' are preserved. Avoid redundant operations like 'aggregate' unless explicitly needed for the deliverable.



### Expansion Order
Follow the sequence: expand_period → expand_store → expand_account to access nested data. Publish immediately when "account_expanded" is produced. Use only expand_period, expand_store, expand_account, and publish tools.

### Resource Efficiency
Reuse available outputs from starting stock (e.g., dictionary_attached, period_expanded) to avoid redundant processing. Directly target the required output (mapped_rows) by applying the correct sequence of operations.

### Validation
Validate the worksheet against the deliverable before publishing. Check for existing expanded groups (store_expanded, period_expanded) and precomputed indices (account_index) to minimize calls.

### Publication Rules
Validate store_totals are generated before publication. Avoid redundant operations when all required outputs are already present. Publish immediately: Submit the worksheet as soon as the required output (e.g., dictionary_attached) is confirmed. Check for "store_totals" output before aggregation. Avoid reapplying operations already performed by the supplier.


## Pre-Expansion Checklist
- Use `inspect` to verify account index and dictionary are present before expanding store
- Confirm store group is exposed and is the outermost remaining group
- Do not expand unless all conditions are met

## Redundancy Avoidance
Only expand groups when they are the outermost remaining group in the worksheet.

## Tool Order
Follow this sequence: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`.

DO NOT skip `load_dictionary` before `index_accounts`. This will void the candidate.

## Processing Steps
Only expand groups (e.g., `store`, `account`) if they are required by the deliverable.

DO NOT expand `store` or `account` unless explicitly needed for the final output.

### Key Steps
1. **Always call index_accounts before map_lines** to ensure account_index is available.
2. **Use aggregate for store_totals** - never map_lines for this output.
3. **Expand period and store groups** if not already expanded in starting_stock.

### Prerequisite Check
Before executing any tool, verify all required prerequisites are available (e.g., account_index for map_lines).

### Validation
After each tool, check outputs match the required deliverables (e.g., store_totals from aggregate).
