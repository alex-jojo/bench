---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Confirm initial state and target match before proceeding. Always expand period group when period key materialization is required in the target.

### Required Output Check
- After each processing step, inspect available_outputs to confirm:
  - `source_rows` is present
  - `store_totals` is generated
  - No missing prerequisites for subsequent tools

### Tool Order and Validation
1. Expand account, period, and store groups to unlock source_rows
2. Check starting_stock for required outputs before processing
3. Verify worksheet contains "dictionary_attached" via inspect. If missing, perform load_dictionary.
4. Follow this sequence: load_dictionary → index_accounts → map_lines → aggregate → publish. Use aggregate when store_totals is required.
5. Do not skip load_dictionary before index_accounts. Always check available_outputs for base_worksheet and source_rows before starting processing.
6. Check that required outputs (account_index, mapped_rows, store_totals) are generated before publishing. Confirm store_totals matches the target deliverable.
7. Publish only after confirming required output is present. DO NOT: Perform mapping or aggregation unless required output is not in starting_stock.



### Prerequisite Checks
- Confirm `dictionary_attached` is present before using `index_accounts`
- Ensure `period_expanded` exists before calling `expand_store`
- Validate `store_expanded` is completed before `map_lines`

### Validation Steps
- Always check available outputs with `inspect` before applying any tool
- Verify required expansions (account, period) are completed before `map_lines`
- Follow `listed_tool_order` to ensure dependencies are met

### Critical Workflow Steps
1. Always call `index_accounts` first to generate `account_index`
2. Verify available_outputs contains required outputs after each processing step
3. Follow listed_tool_order strictly
4. Never publish until all required outputs are confirmed

### Validation Checklist
- [ ] Executed `index_accounts`
- [ ] Confirmed `account_index` in available_outputs
- [ ] Verified no missing prerequisites for `map_lines`



[See workflow-validation.md for detailed validation patterns]
