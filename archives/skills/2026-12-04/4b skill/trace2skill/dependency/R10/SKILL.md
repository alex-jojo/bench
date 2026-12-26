# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Pre-check Outputs**: Always call `inspect` before any tool to verify available_outputs.
2. **Follow Tool Order**: Use `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` in sequence.
3. **Focus on Deliverables**: Only apply tools that contribute to `store_totals` (e.g., avoid redundant expansions).

4. **Validate Prerequisites**: If a tool requires inputs (e.g., `map_lines` needs `source_rows`), ensure they are present via `inspect` before calling the tool.
5. **Pre-publish Validation**: Check that all required outputs (e.g., `period_expanded`) are present in available_outputs before calling `publish`.

## Tool Order
Follow the predefined tool order in `listed_tool_order` to maintain data flow and avoid missing prerequisites.

## Reuse Available Outputs
Leverage pre-existing outputs from the starting stock (e.g., `store_expanded`, `dictionary_attached`) to minimize redundant processing.

## Minimal Steps
Perform only the essential operations needed to produce `mapped_rows` and avoid unnecessary tool calls.

## Validation Checklist
1. Verify starting stock contains required outputs
2. Confirm tool order matches `listed_tool_order`
3. Avoid applying already performed operations
4. Publish only when worksheet meets deliverable requirements

- [Prerequisite Checks](references/prerequisite-checks.md)
- [Workflow Patterns](references/workflow-patterns.md)


## Prerequisite Checks

Before applying any tool, use `inspect` to verify if required outputs are already available. This prevents redundant operations and ensures valid processing sequences.

## Tool Order Constraints

Follow this sequence: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`. Skipping steps (e.g., expanding accounts before mapping) causes premature failures.

## Expansion Sequence

Follow the expansion sequence: `expand_store` → `expand_period` → `expand_account` sequentially to ensure prerequisite outputs are available. Verify outputs after each expansion before proceeding.

## Validation Checklist

1. Verify starting stock contains required outputs
2. Confirm tool order matches `listed_tool_order`
3. Avoid applying already performed operations
4. Publish only when worksheet meets deliverable requirements

## File references/prerequisite-checks.md

## Prerequisite Checks
1. Always use `inspect` to verify if required outputs are already available.
2. Skip reapplying tools that have already been executed.
3. Follow the prescribed tool order to avoid invalid operations.
4. Check starting stock for preloaded outputs before processing.
5. Validate that all prerequisites are met before applying any tool.

## File references/workflow-patterns.md

## Tool Order
1. Call `load_dictionary` first to build the dictionary.
2. Use `index_accounts` after `load_dictionary` to generate `account_index`.
3. Expand accounts with `expand_account` before mapping.
4. Use `map_lines` only after `source_rows` is confirmed via `inspect`.
5. Aggregate results with `aggregate` to produce `store_totals`.

### Output Validation
- Always run `inspect` before tool calls.
- Check for missing prerequisites (e.g., `source_rows` for `map_lines`).

