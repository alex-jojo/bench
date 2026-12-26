# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## References
- [Dependency Check Patterns](references/dependency-check-patterns.md): Detailed examples of prerequisite validation workflows.
- [Pipeline Examples](references/pipeline-examples.md): Example processing sequences for common deliverables.
- [Workflow Patterns](references/workflow-patterns.md): Required output validation examples and dependency resolution workflows.


## Key Workflow Rules

1. **Verify prerequisites before expansion**: Use `inspect` to confirm period group exposure and data availability before applying `expand_period`.
2. **Validate prerequisites with inspect**: Confirm required inputs (e.g., `source_rows`, `dictionary_attached`) exist in available_outputs using `inspect` before expansions or critical operations.
3. **Prioritize target-aligned operations**: Address steps directly contributing to the deliverable (e.g., `expand_period` for period key materialization, `expand_account` for source_rows) before unrelated tasks.
4. **Sequence dependencies**: Always execute `load_dictionary` before `index_accounts`; confirm `dictionary_attached` exists via `inspect` before using `index_accounts`.
5. **Pre-execution checks**: Use `inspect` to validate worksheet state, available_outputs, and remaining work units before expansions or resource-consuming operations.
6. **Avoid redundant operations**: Skip steps already completed by the supplier (e.g., `load_dictionary` if `dictionary_attached` exists in starting_stock).
7. **Track resources proactively**: Use `inspect` to confirm sufficient work_units remain before executing resource-consuming operations.


## Verification Checkpoints
- [ ] Confirm `dictionary_attached` exists in available_outputs before calling `load_dictionary`
- [ ] Ensure `expand_account`/`expand_period`/`map_lines` are completed before attempting `aggregate`
- [ ] Validate `source_rows` is generated as the minimal required output for most deliverables
- [ ] Use `inspect` after every action to update awareness of available_outputs and avoid voided operations


## Critical Processing Sequence
Follow this validated order to avoid candidate voiding:
1. `expand_period` → unlocks period groups
2. `load_dictionary` → attaches account dictionary
3. `index_accounts` → creates `account_index`
4. `expand_account` → generates `account_expanded`
5. `map_lines` → produces `mapped_rows`
6. `aggregate` → generates `store_totals`
7. `publish` → submit when all required outputs are complete

## Resource Optimization Rules
- Minimum 4-call sequence: expand → index → map → aggregate
- Avoid redundant expansions: check starting_stock first
- Never reprocess `account_index` or `dictionary_attached`
- Use exactly 3 work units by skipping optional expansions
- Publication requires `source_rows` availability (unlocked via store→period→account expansion sequence)


## Publication Validation
Always inspect the worksheet's available outputs using `inspect` before calling `publish`. Confirm that all required deliverables (e.g., `account_expanded`, `mapped_rows`, `store_totals`) are explicitly present and complete.

## Optimization Principles
- Follow the minimal call path: `index_accounts` → `expand_account` → `publish`
- Avoid `map_lines` and `aggregate` unless summary reporting is explicitly required
- Check for existing `source_rows` in available_outputs before initiating new processing
- Prioritize publication when requirements are met to conserve work units


## File references/dependency-check-patterns.md

---
title: Dependency Check Patterns
---

# Dependency Check Patterns

## Prerequisite Validation Workflow

1. **Inspect available outputs** before executing critical tools:
   ```python
   inspect()  # Check for dictionary_attached, account_expanded, etc.
   ```

2. **Validate index_accounts prerequisites**:
   - Confirm `dictionary_attached` exists (from `load_dictionary`)
   - Confirm `account_expanded` exists (from `expand_account` if needed)

3. **Example sequence**:
   ```python
   load_dictionary()  # Attaches account dictionary
   expand_account()   # Opens account groups
   inspect()          # Verify dictionary_attached is available
   index_accounts()   # Now safe to execute
   ```

## Common Dependency Chains

| Tool           | Required Prerequisite       |
|----------------|-----------------------------|
| index_accounts | dictionary_attached         |
| aggregate      | mapped_rows                 |
| map_lines      | source_rows (supplied)      |

## File references/pipeline-examples.md

---
name: pipeline-examples
description: Example processing sequences for common deliverables
---

# Processing Pipeline Examples

## Example 1: Delivering source_rows
1. `expand_account` → `expand_period` → `map_lines`  
   *(Required for any deliverable dependent on mapped financial lines)*

## Example 2: Delivering store_totals
1. `expand_store` → `aggregate`  
   *(Required for store-level summary reports)*

## Example 3: Hybrid deliverable (source_rows + store_totals)
1. `expand_account` → `expand_period` → `map_lines` → `expand_store` → `aggregate`

## File references/workflow-patterns.md

# Workflow Patterns
## Required Output Validation Examples
- Example 1: Verify `mapped_rows` exists before using `aggregate`
- Example 2: Confirm `account_expanded` is present before publication

## Dependency Resolution Workflows
- Sequence: `expand_period` → `load_dictionary` → `index_accounts` → `expand_account` → `map_lines` → `aggregate` → `publish`
- Avoid: Applying `aggregate` without `mapped_rows` in available_outputs

