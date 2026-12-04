# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Rules
1. **Inspect First**: Use `inspect` to confirm prerequisites (e.g., `mapped_rows`, `source_rows`) exist before applying operations like `expand_period`, `map_lines`, or `index_accounts`.
2. **Respect Dependencies**: Follow the sequence: `load_dictionary` → `index_accounts` → `expand_account` → `expand_period` → `expand_store` → `map_lines` → `aggregate`. Skip steps already present in `starting_stock`.
3. **Output Reuse**: Check `available_outputs` to avoid redundant expansions. Reuse pre-existing `account_expanded`, `period_expanded`, or `store_expanded` if available.
4. **Validation Checkpoints**: After each operation, verify output availability via `inspect`. Before aggregation, confirm all grouping dimensions (store, period, account) are expanded.
5. **Minimal Calls**: Execute only essential operations. For deliverables requiring `mapped_rows`, follow: `index_accounts` → `expand_store` → `map_lines` → `publish`. For `store_totals`, include `aggregate` after expansions.
6. **Immediate Publication**: Publish when deliverable outputs (e.g., `mapped_rows`, `store_totals`) are confirmed in `available_outputs` with no unmet dependencies.

- See [dependency-chains](references/dependency-chains.md) for required output dependencies

- See [expansion-workflow](references/expansion-workflow.md) for group expansion protocols

- See [workflow-patterns](references/workflow-patterns.md) for valid operation sequences


## File references/dependency-chains.md

```markdown
# Output Dependency Chains

## Required for mapped_rows:
1. `expand_store` (from initial_stock)
2. `map_lines`

## Required for store_totals:
1. `expand_store` (from initial_stock)
2. `aggregate`

## Critical Validation Points:
- Always verify initial_stock contains required base outputs
- Never reapply operations already in initial_stock
- Use `inspect` before expansions
- Before aggregation, ensure all grouping dimensions (store, period, account) are expanded
```

## File references/expansion-workflow.md

---
name: expansion-workflow
description: Step-by-step group expansion protocol

# Group Expansion Protocol

## Mandatory Expansion Sequence
1. **Account Expansion** (`expand_account`) - Required to unlock `account_index`
2. **Period Expansion** (`expand_period`) - Required for time-based aggregation
3. **Store Expansion** (`expand_store`) - Required to reveal `source_rows`

## Verification Checkpoints
After each expansion, run `inspect` to confirm:
- `account_expanded` appears after `expand_account`
- `period_expanded` appears after `expand_period`
- `store_expanded` appears after `expand_store`
- `source_rows` becomes available after store expansion

## Publishing Conditions
Only publish when:
- `source_rows` is in `available_outputs`
- All mapping and aggregation prerequisites are complete
- No unmet dependencies remain

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Correct operation sequencing examples
---

# Workflow Patterns

## Valid Sequence Example
1. `load_dictionary` → produces `dictionary_attached`
2. `index_accounts` → produces `account_index`
3. `expand_account` → produces `account_expanded`
4. `expand_period` → produces `period_expanded`
5. `expand_store` → produces `store_expanded` and `source_rows`
6. `map_lines` → produces `mapped_rows`
7. `aggregate` → produces `store_totals`

## Key Validation Steps
- Before `expand_period`: Check for `account_expanded`
- Before `aggregate`: Ensure `period_expanded` and `store_expanded` are available
- Never apply expansions without confirming prerequisites via `inspect`

