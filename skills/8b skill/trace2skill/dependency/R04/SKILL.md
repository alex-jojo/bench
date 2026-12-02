# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

See [dependency-patterns](references/dependency-patterns.md) for detailed workflow requirements and [required-expansions](references/required-expansions.md) for mandatory expansion sequence.

## Critical Workflow Requirements
1. **Inspect first**: Use `inspect` to verify available_outputs before irreversible operations (e.g., `load_dictionary`, `expand_*`, `map_lines`). Confirm required outputs like `mapped_rows`, `period_expanded`, and `dictionary_attached` are present.
2. **Strict sequencing**: Follow this order: `index_accounts` → `load_dictionary` → expand groups (store, period, account) → `map_lines` → `aggregate` → `publish`. Expansion tools require closed groups; avoid redundant processing.
3. **Prioritize deliverables**: Generate `mapped_rows` and `store_totals` before publishing. Never skip period/account/store expansions, as they are foundational for accurate mapping.
4. **Failure safeguards**: Do not call `map_lines` without `period_expanded`; do not publish without `mapped_rows` and `store_totals`. Use `inspect` before each tool invocation to prevent voiding workflows.

## Required workflow steps
1. Load dictionary (`load_dictionary`) before mapping
2. Index accounts (`index_accounts`) after dictionary attachment
3. Map lines (`map_lines`) using indexed accounts
4. Expand groups (accounts/periods/stores) in required sequence
5. Aggregate (`aggregate`) to produce `store_totals`
6. Publish only after complete processing

## Key Strategies
- **Direct Expansion**: Use tools like `expand_store` for `store_expanded` to target required outputs directly
- **Verification**: Inspect worksheet state after critical operations (e.g., expansions, mappings)
- **Minimal Sequence**: Prioritize core operations over exploratory steps

## Validation Checklist
- Always inspect available_outputs before acting
- Ensure all required outputs (e.g., `store_expanded`, `mapped_rows`) are present
- Avoid redundant expansions of unrelated groups
- Confirm prerequisites (e.g., `dictionary_attached`) exist before applying operations
- Publish immediately when deliverable (e.g., `store_totals`) is complete


## File references/dependency-patterns.md

### Prerequisite Validation
Before executing:
1. Check `available_outputs` for required inputs
2. Confirm `starting_stock` contains all necessary base data
3. Validate tool prerequisites from public rules

### Irreversible Operation Safeguards
- `load_dictionary` requires `dictionary_attached` in `starting_stock`
- `expand_*` tools require closed groups
- `map_lines` needs `account_index` and `dictionary_attached`

### Workflow Order Enforcement
1. Index accounts (`index_accounts`)
2. Attach dictionary (`load_dictionary`)
3. Expand groups (`expand_store`, `expand_period`, `expand_account`)
4. Map lines (`map_lines`)
5. Aggregate (`aggregate`)
6. Publish

## File references/required-expansions.md

## Mandatory Expansion Sequence
Always expand period, store, and account groups in this order. Missing any step will prevent publication. Use `inspect` to confirm each expansion produces its output before proceeding.

