# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Workflow Steps
1. Prioritize tools that directly produce required outputs (e.g., `expand_store` for `store_expanded`) to minimize calls
2. Inspect output availability after critical operations (e.g., after expanding groups) before submission
3. Avoid redundant inspections or actions that don't contribute to the final deliverable
4. Validate all required outputs are present before calling `publish`

### Key Strategies
- Prioritize generating the exact deliverable (`period_expanded`) first to minimize steps
- Reorder independent operations (like group expansions) optimally for efficiency
- Validate `available_outputs` before publishing to avoid failed attempts

### Best Practices
- **Verify prerequisites**: Check `available_outputs` before processing to avoid missing dependencies.
- **Minimize tools**: Use only necessary operations (e.g., `expand_period` instead of store/account) to reduce calls.
- **Validate outputs**: Confirm new outputs like `account_index` or `period_expanded` are in `available_outputs` after each step.

## Common Pitfalls
- Do not publish until all required outputs are generated
- Never skip `map_lines` after `index_accounts`
- Avoid transformations that could overwrite essential data
- Always check available_outputs before tool calls
- Do not use `aggregate` without first creating `mapped_rows`


## Learning objective

## Critical Workflow Requirements
1. **Verify all target-specific outputs** exist before publishing
2. **Expand all groups** explicitly mentioned in the target
3. **Check processing sequence** - expansions must precede aggregations
4. Use `inspect` to confirm available_outputs before each operation

## Mandatory Processing Sequence
1. Always execute: `index_accounts` → `map_lines` → `aggregate`
2. Never expand period/store/account groups unless explicitly required by the deliverable
3. Verify `account_index` exists before any aggregation

## Critical Checks Before Submission
1. Inspect initial available_outputs for pre-existing required outputs
2. Perform only necessary processing steps for the deliverable
3. Confirm no redundant transformations will overwrite essential data
4. Only publish when all required outputs match the deliverable specification

- [expansion-checks](references/expansion-checks.md)

## File references/expansion-checks.md

## Expansion Checks
1. Use `inspect` to verify if `account_expanded`/`period_expanded`/`store_expanded` already exists
2. Only call `expand_*` if the corresponding output is missing
3. Validate that expansion is needed before applying single-use operations

*Use `inspect` iteratively to track available_outputs and performed_actions.

