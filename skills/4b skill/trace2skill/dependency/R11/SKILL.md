---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow this sequence: 1) Load dictionary with load_dictionary, 2) Build account index with index_accounts, 3) Expand account/store/period groups when source_rows are not fully populated, 4) Map lines with map_lines when possible, 5) Aggregate with aggregate to produce store_totals, 6) Verify base_worksheet, account_expanded, period_expanded, and dictionary_attached are present before proceeding, 7) Only publish when mapped_rows meet deliverable requirements and no unmet prerequisites exist.

Always check available_outputs before executing a tool to ensure all prerequisites are met. Follow the listed_tool_order strictly: load_dictionary → index_accounts → expand_account → expand_store → expand_period → map_lines → aggregate → publish. Use inspect after each tool execution to verify outputs and tool order.

Avoid unnecessary expansions (expand_account, expand_period, expand_store) unless required by the deliverable's grouping keys. Check that starting_stock includes base_worksheet, account_expanded, and dictionary_attached before beginning processing. After aggregate produces store_totals, perform a final inspect to confirm output matches target delivery.

Follow this sequence: 1) Confirm initial state with `inspect` and verify `base_worksheet` and `account_expanded` exist. 2) Expand required groups: `expand_account` → `expand_store` → `expand_period`. 3) Check `account_index` exists; if missing, run `index_accounts`. 4) Ensure `period_expanded` is present before publishing. 5) Map lines with `map_lines` and verify `mapped_rows` exists. 6) Only publish when `store_totals` and `mapped_rows` are complete.

Always validate: - `account_index` exists before processing
- `period_expanded` is present before publish
- `store_totals` is generated via aggregation
- `mapped_rows` is produced before final submission

## Required Outputs
- Always generate 'source_rows' as the foundation before any mapping or aggregation
- Verify 'dictionary_attached' is present before mapping

## Publication Checklist
- Confirm 'source_rows' is in available_outputs
- Ensure 'dictionary_attached' is present
- Verify all grouping keys are expanded (e.g., period_expanded, store_expanded)
- Always confirm 'period_expanded' is available before publication
