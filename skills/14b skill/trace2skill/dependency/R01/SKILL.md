# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Sequence
1. **Expand Groups**: Follow this order to unlock source_rows: `expand_period` → `expand_store` → `expand_account`
2. **Attach Dictionary**: Use `load_dictionary` to prepare account mappings (produces `dictionary_attached`)
3. **Index Accounts**: Run `index_accounts` to create `account_index` (requires `account_expanded`)
4. **Map Source Rows**: Apply `map_lines` to assign reporting lines (requires `dictionary_attached`)
5. **Aggregate Results**: Use `aggregate` to create `store_totals` (requires `mapped_rows`)
6. **Publish Final Output**: Submit via `publish` when `store_totals` is complete

**Strict Dependency Rules**: Each step's output is required for the next step. Never reuse outputs from previous orders. Always validate available_outputs after each operation.


## Validation Checkpoints
- [ ] Confirm `source_rows` exists and target output is missing before starting
- [ ] Verify `account_expanded` exists before running `index_accounts`
- [ ] Check `dictionary_attached` is present before `map_lines`
- [ ] Confirm `mapped_rows` is available before `aggregate`
- [ ] Validate `store_totals` matches deliverable requirements before `publish`
- [ ] Use `inspect` after each operation to track progress and verify prerequisites


## Resource Optimization
- Use `inspect` to validate prerequisites before applying tools
- Check available_outputs to avoid redundant operations
- Publish immediately when all deliverable requirements are met, avoiding unnecessary intermediate steps


**Reference:** [Expansion order patterns](references/expansion-order.md) for nested group processing rules. See [Dependency Checks and Inspection Workflow](references/dependency-checks.md) for detailed prerequisite validation. See [Group Expansion Procedure](references/expansion-procedure.md) and [Dictionary Attachment Guide](references/dictionary-attachment.md) for implementation details.


## File references/dependency-checks.md

# Dependency Checks and Inspection Workflow

## Detailed Prerequisite Validation Steps
1. **Initial inspection**: At the start of the order, use `inspect` to identify available outputs and operation history.
2. **Prerequisite mapping**: For each operation, confirm its required inputs are present in available_outputs.
3. **Execution validation**: After key steps (e.g., dictionary attachment), use `inspect` to verify outputs before proceeding.

## Common Failure Patterns
- Expanding groups without prerequisite outputs (e.g., `expand_account` without `dictionary_attached`)
- Applying `index_accounts` before `load_dictionary`
- Unnecessary expansions (e.g., `expand_period` when not required by deliverable)

## File references/dictionary-attachment.md

---
name: dictionary-attachment
description: When to use load_dictionary tool
---

# Dictionary Attachment Guide

## When Required
Use `load_dictionary` when:
- The work order requires account mapping
- `account_index` is needed for processing
- Dictionary data is explicitly requested in deliverables

## Workflow Examples
1. Attach dictionary with `load_dictionary`
2. Validate with `inspect` for `dictionary_attached`
3. Proceed with `map_lines` or `expand_account` as needed

## File references/expansion-order.md

---
name: expansion-order
description: Rules for processing nested group expansions in workflow dependency tasks.
---

# Expansion Order Patterns

## Core Principle
Always open outermost groups first when processing nested structures. For example:

1. `expand_period` (outermost)
2. `expand_store` (child of period)
3. `expand_account` (child of store)

This sequence ensures parent-child relationships are resolved before accessing leaf nodes.

## Validation Checkpoints
- After `expand_period`, confirm `period_expanded` is in available_outputs
- After `expand_store`, confirm `store_expanded` is in available_outputs
- After `expand_account`, confirm `account_expanded` is in available_outputs

## Publication Rule
Only call `publish` when `account_expanded` is present in available_outputs, regardless of other unprocessed groups.

## File references/expansion-procedure.md

---
name: expansion-procedure
description: Step-by-step group expansion requirements for data availability
---

# Group Expansion Procedure

## Required Expansion Order
1. **Store Expansion**: Call `expand_store` first to expose `source_rows`
2. **Account Expansion**: Use `expand_account` only after store data is available
3. **Period Expansion**: Finalize with `expand_period` if time-based grouping required

## Validation Checklist
- [ ] Confirm `store_expanded` appears in available outputs
- [ ] Verify `source_rows` are accessible before mapping
- [ ] Use `inspect` to confirm group expansion status
- [ ] Never skip expansion steps even if data appears prematurely

