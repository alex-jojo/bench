---
name: dependency-r10-r17
description: |
  Provisional Skill: **Map Lines Before Aggregation With Validation**
---

### Provisional Skill: **Map Lines Before Aggregation With Validation**

**Supported Rule**:  
If the deliverable requires `mapped_rows` (e.g., reporting-line detail), **`map_lines` must be executed before any aggregation**. The trajectory shows that attempting `aggregate` without first producing `mapped_rows` voids the candidate, as aggregation likely depends on mapped data. This rule now includes explicit prerequisite validation to ensure dependencies are satisfied before execution.

**Applicability**:  
- **Ruled Out**: Using `aggregate` directly after `index_accounts` (as in trajectory R17) is invalid. The error occurred because `aggregate` likely requires `mapped_rows` as input, which was not yet generated.  
- **Untested Possibility**: Whether `aggregate` could be used *after* `map_lines` to produce `store_totals` (if required) remains untested in this case.  

**Unresolved Cases**:  
- No evidence confirms whether `aggregate` is required for this deliverable (the target is `mapped_rows`, not `store_totals`).  
- Alternative paths (e.g., reordering `expand_*` operations) are not evaluated here.  

**Observations from R17**:  
- `index_accounts` succeeded but did not enable `aggregate`.  
- `aggregate` failed with irreversible void, indicating a missing prerequisite (likely `mapped_rows`).  

**Preserved Alternatives**:  
- The necessity of `map_lines` for this task is inferred but not explicitly validated in this trajectory.  
- Other dependencies (e.g., `expand_store` or `load_dictionary`) are not shown to affect this rule.

## Purpose
Ensure `map_lines` is executed before `aggregate` by validating prerequisites to prevent irreversible failures.

## When to Use
- When preparing to execute `map_lines` or `aggregate`
- When verifying that `source_rows` exists before `map_lines` and `mapped_rows` exists before `aggregate`

## Inputs / Expected Context
- Current worksheet state (including `available_outputs`, `starting_stock`, and remaining work units)
- Target operation (`map_lines` or `aggregate`)
- Prerequisite dependencies (e.g., `source_rows` for `map_lines`, `mapped_rows` for `aggregate`)

## Workflow
1. [reuse skill: inspect-and-validate-prerequisites | when: before executing map_lines or aggregate | provides: prerequisite validation]
2. If prerequisites are satisfied, execute `map_lines` to produce `mapped_rows`
3. If `aggregate` is required, validate `mapped_rows` exists before executing it
4. Skip operations with unmet prerequisites to avoid voiding the candidate

## Verification
- Confirm prerequisite validation was executed before `map_lines` and `aggregate`
- Ensure `map_lines` is only executed when `source_rows` exists
- Ensure `aggregate` is only executed when `mapped_rows` exists

## Constraints / Guardrails
- Operations with unmet prerequisites must be skipped to avoid voiding the candidate
- Redundant inspections or operations that do not contribute to the deliverable should be avoided
- Always validate prerequisites using the shared inspection skill before executing any operation

## Output
A worksheet state where `map_lines` is executed only when `source_rows` exists, and `aggregate` is executed only when `mapped_rows` is available, ensuring dependency-compliant processing.
