# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Key Workflow Rules

1. **Validate prerequisites first**: Confirm required inputs (e.g., `mapped_rows`, `source_rows`) exist via `inspect` before irreversible operations.
2. **Respect tool dependencies**: Follow this sequence: `load_dictionary` → `index_accounts` → `expand_period` → `map_lines` → `aggregate`.
3. **Use inspection proactively**: Call `inspect` after critical steps to verify output availability and avoid invalid states.
4. **Verify group exposure**: Use `inspect` to confirm groups are exposed before expansion operations.
5. **Prioritize task outputs**: Expand groups directly required by the deliverable first (e.g., period group if period keys are needed).


## Critical Workflow Sequence
1. **Expand period groups** first using `expand_period` to expose `source_rows`
2. **Attach account dictionary** with `load_dictionary` to enable mapping/aggregation
3. **Index accounts** using `index_accounts` to create `account_index`
4. **Map lines** via `map_lines` (requires `account_index` and `dictionary_attached`)
5. **Aggregate** with `aggregate` to produce `store_totals`
6. **Verify** all required outputs (`mapped_rows`, `store_totals`) exist before executing `publish`

DO NOT apply `map_lines` without completing both `index_accounts` and `load_dictionary` first. Check for `source_rows` after period expansion and confirm deliverable completeness before final publication.


## Validation Checkpoints
- [ ] Confirm `base_worksheet` is in starting_stock before first action
- [ ] Ensure `source_rows` appears in available_outputs after `expand_period`
- [ ] Verify `mapped_rows` and `store_totals` exist before publishing
- [ ] Confirm `dictionary_attached` exists before calling `map_lines`
- [ ] Inspect output counts: `mapped_rows` should match `source_rows` count


## Common Pitfalls
- ❌ Reusing single-use operations (check `starting_stock` first)
- ❌ Skipping group expansions before mapping/indexing
- ❌ Applying operations without verifying prerequisites via `inspect`
- ❌ Publication without final `inspect` verification


## Reference Materials
- [Dependency Chain Guide](references/dependency-chain.md): Detailed steps for expanding groups and sequencing operations.
- [Workflow Patterns](references/workflow-patterns.md): Correct sequences for dictionary attachment, publication validation, and prerequisite checks.


## File references/dependency-chain.md

---
name: dependency-chain-guide
description: Step-by-step workflow for expanding groups and sequencing operations.
---

# Dependency Chain Workflow

## Required Sequence
1. **Expand period group** (`expand_period`) to expose `source_rows`
2. **Map lines** (`map_lines`) using `source_rows` to produce `mapped_rows`
3. **Aggregate** (`aggregate`) `mapped_rows` to generate `store_totals`

## Validation Checkpoints
- Before `map_lines`: Confirm `source_rows` exists in `available_outputs`
- Before `aggregate`: Ensure `mapped_rows` is present
- Final output must include `store_totals` to satisfy deliverables

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Correct workflow sequences for common deliverables
---

# Workflow Patterns

## Dictionary Attachment Pattern
1. Execute `load_dictionary` immediately when 'dictionary_attached' is a deliverable
2. Verify output via `inspect` before proceeding
3. Avoid expanding groups until dictionary is attached

## Publication Validation Pattern
1. After completing required outputs, run `inspect` to confirm deliverables
2. Only use `publish` when worksheet meets all target requirements
3. Never assume outputs are present without verification

## Prerequisite Validation Pattern
1. Always expand required groups (store, period, account) first
2. Verify `source_rows` contains complete dimensional data
3. Ensure `account_index` is built before mapping
4. Confirm `mapped_rows` contains complete dimensional keys before aggregation

