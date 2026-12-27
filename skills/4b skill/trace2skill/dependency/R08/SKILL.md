---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Required Operations
1. Always start with `inspect` to verify initial state and available outputs
2. Expand period group first (expand_period), then account group (expand_account), then store group (expand_store)
3. Execute `index_accounts` to build account index
4. Run `load_dictionary` to attach account dictionary
5. Apply `map_lines` to assign reporting lines
6. Confirm `mapped_rows` output matches target
7. Aggregate using `aggregate` to generate store_totals
8. Publish only when worksheet meets deliverable requirements

### Validation Check
- Ensure `account_index` and `dictionary_attached` are present
- Verify `mapped_rows` contains all source postings
- Confirm `store_totals` exists before publishing
- Check `store_expanded` exists before `index_accounts`
- Do not apply operations that lack required inputs (e.g. `aggregate` without `store_totals`)

## Reference: Processing Order
[See references/processing-order.md for detailed steps]
