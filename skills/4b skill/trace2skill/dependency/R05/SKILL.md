---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Required Workflow Sequence
1. Load dictionary (`load_dictionary`) to establish account mappings
2. Expand account group (`expand_account`) to materialize account codes
3. Expand period group (`expand_period`) to materialize period codes
4. Expand store group (`expand_store`) to materialize store codes
5. Map lines (`map_lines`) using expanded data
6. Publish only when `mapped_rows` meet the target requirements

### Validation Checks
- Confirm `dictionary_attached` is present before expanding
- Ensure `account_expanded` exists before proceeding
- Verify `period_expanded` is available before expanding store
- Confirm `store_expanded` is present before mapping
- Validate `mapped_rows` match the target requirement before publishing

### Minimal Baseline
- If dictionary is already attached, skip `load_dictionary`
- Avoid redundant operations beyond required outputs
- Always verify initial state contains `base_worksheet` and `account_index` from starting_stock

### Publication Checklist
- Use exactly 4 work units and 4 calls
- Do not void candidates or apply redundant operations
- Confirm all required outputs (account_expanded, period_expanded, store_expanded, dictionary_attached, store_totals) are present
- Use `inspect` after each tool to confirm outputs match expected results
- Only publish when: 1. All required outputs are present 2. The worksheet meets deliverable criteria 3. No missing prerequisites exist
