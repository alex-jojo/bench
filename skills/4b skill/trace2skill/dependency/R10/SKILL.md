# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Workflow Sequence
1. Always execute `load_dictionary` first to attach the account dictionary.
2. Expand store → period → account groups: `expand_store` → `expand_period` → `expand_account`
3. Run `index_accounts` to build the account index.
4. Execute `map_lines` to generate `mapped_rows`.
5. Apply `aggregate` to produce `store_totals`.
6. Finalize with `publish` after verifying all outputs.

### Prerequisite Checks
- Confirm `dictionary_attached` is present
- Verify `store_expanded` and `period_expanded` are expanded
- Ensure `account_index` is available before `map_lines`
- Check `store_totals` exists before publishing

### Validation Steps
- Inspect worksheet state before each tool application
- Confirm required outputs (e.g., `source_rows`, `mapped_rows`) are present
- Avoid reapplying tools already performed by the supplier
- Validate `store_totals` matches expected aggregation

### Expansion Order
Expand store first, then period, then account groups to ensure proper grouping dimensions.

### Output Alignment
- Use `source_rows` instead of `mapped_rows` unless explicitly required
- Ensure `period_expanded` and `store_expanded` are used as starting stock
- Map lines to reporting lines, not arbitrary identifiers

### Critical Warnings
DO NOT skip dictionary loading or account indexing.
DO NOT reapply tools already performed by the supplier.
Check worksheet state and target before applying dependencies.


### Validation Reference
For detailed validation patterns, see [references/validation-checks.md](references/validation-checks.md).


### Prerequisite Reference
For detailed prerequisite checks, see [references/prerequisite-checks.md](references/prerequisite-checks.md).


## File references/prerequisite-checks.md

## Prerequisite Checks
- Always expand account groups before mapping lines.
- Use pre-expanded periods and stores from starting stock.
- Verify indices are built before mapping.
- Follow the tool order strictly to avoid voided operations.

## File references/validation-checks.md

## Validation Check Patterns
1. Always inspect the worksheet state before applying tools.
2. Verify that required grouping keys (e.g., period, store) are exposed.
3. Check if outputs like `period_expanded` are already present.
4. Avoid redundant operations by checking if a tool has already been applied.
5. Focus on the target output (e.g., `period_expanded`) in all steps.

