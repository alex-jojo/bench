# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Follow the public task/tool interface, prioritizing these dependencies: 1) Attach account dictionary before indexing accounts 2) Index accounts before mapping lines 3) Use minimal four-step sequence (dictionary load → index → map → publish) when possible.



## Critical Workflow Dependencies
1. **Dictionary prerequisite**: Execute `load_dictionary` first to produce `dictionary_attached` before `index_accounts`
2. **Index prerequisite**: `account_index` must exist before `map_lines` can succeed
3. **Optimal sequence**: Four-step workflow (dictionary load → index → map → publish) achieves minimum call count when deliverable requires simple mapping



## Prerequisite Validation
Always check `available_outputs` to confirm prerequisites are met before executing operations. Failure to validate prerequisites is a common error.



## Avoid Unnecessary Operations
Do not perform expansions (`expand_account`, `expand_period`, `expand_store`) or aggregations (`aggregate`) unless required by the deliverable. These operations consume work units without producing needed outputs for simple mapping tasks.



## Output Verification Checkpoints
After each operation, check `available_outputs` to confirm:
- `dictionary_attached` exists before `index_accounts`
- `account_index` exists before `map_lines`
- `mapped_rows` exists before `publish`
- `store_totals` is available for final publication



## Deliverable-Specific Sequences
- For mapping deliverables: `expand_store` → `index_accounts` → `expand_account` → `map_lines`
- For publication deliverables: `load_dictionary` → `index_accounts` → `map_lines` → `publish`
- For aggregation deliverables: `map_lines` → `aggregate` → `publish`



## Efficiency Optimization
- Track total calls but prioritize minimal required operations.
- Inspection steps are optional but recommended for validation.
- Reuse supplied/completed outputs whenever possible.



## Common Pitfalls
- ❌ Applying 'aggregate' without first creating 'mapped_rows' via 'map_lines'
- ❌ Skipping prerequisite checks for operations
- ❌ Adding unnecessary steps like indexing when not required



## Minimal Processing Path
1. **Verify base worksheet contents first** - Use `inspect` immediately to confirm if required outputs like `source_rows` are already present in `starting_stock` before performing expansions or mappings.
2. **Map tool outputs to deliverables** - Recognize that `mapped_rows` ≠ `source_rows`; only publish when deliverable requirements are explicitly met.
3. **Prioritize minimal steps** - If `source_rows` exist in starting_stock, bypass all processing steps and publish directly. Avoid index_accounts, expand_* operations, and aggregation unless required by the deliverable.



## Reference Materials
- See [Dependency Patterns](references/dependency-patterns.md) for workflow sequences
- See [Operation Prerequisites](references/dependency-checklist.md) for tool requirements


## File references/dependency-checklist.md

---
name: dependency-checklist
description: Prerequisite requirements for each processing tool
---

# Operation Dependency Checklist

## Required Prerequisites
| Tool         | Required Input       | Produced Output       |
|--------------|----------------------|-----------------------|
| `map_lines`  | `source_rows`        | `mapped_rows`         |
| `index_accounts` | `account_expanded` | `account_index`       |
| `aggregate`  | `mapped_rows`        | `store_totals`        |
| `expand_account` | none             | `account_expanded`    |
| `expand_period`  | none             | `period_expanded`     |
| `expand_store`   | none             | `store_expanded`      |

## Workflow Sequence
1. Expand groups (`expand_...`) first
2. Index accounts (`index_accounts`) after expansion
3. Map lines (`map_lines`) after source data is available
4. Aggregate (`aggregate`) after mapping completes

## File references/dependency-patterns.md

---
name: dependency-patterns
description: Detailed workflow patterns for managing dependencies in work orders
---

# Dependency Management Patterns

## Critical Precondition Checks
Always validate these before using dependent tools:
- `load_dictionary` must complete before `index_accounts`
- `dictionary_attached` must be in `available_outputs` before mapping or aggregation

## Inspection Workflow
After expanding accounts:
1. Call `inspect` to confirm worksheet state
2. Check for presence of:
   - `dictionary_attached`
   - `source_rows` (if required by downstream tools)
3. Only proceed if all prerequisites are met

## Error Recovery Pattern
If a tool fails due to missing dependencies:
1. Identify the missing output from the error message
2. Re-execute the prerequisite operation
3. Re-validate with `inspect` before retrying the original tool

