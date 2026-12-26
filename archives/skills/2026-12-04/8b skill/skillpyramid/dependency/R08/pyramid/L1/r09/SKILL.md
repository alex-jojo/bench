---
name: dependency-r08-r09
description: |
  Expand the store group before indexing accounts when source_rows are unavailable, reusing the expand-group skill.
---

### Provisional Skill: **"Expand the store group before indexing accounts when source_rows are unavailable."**

#### **Supported Rules**  
1. **Dependency Chain**: To generate `account_index`, the tool `index_accounts` requires `source_rows`, which is unlocked by expanding the store group via `expand_group`.  
   - **Applicability**: This sequence is valid when `source_rows` is not initially available in `starting_stock` (as observed in trajectory R09).  
   - **Evidence**: Trajectory R09 shows that `source_rows` appeared after `expand_group` (step 2), enabling `index_accounts` (step 3) to produce `account_index`.  

2. **Publication Timing**: Once `account_index` is created, `publish` can be used to submit the deliverable.  
   - **Applicability**: Valid when the worksheet meets the target output (`account_index`) and resources (work units, calls) permit.  
   - **Evidence**: Trajectory R09’s `publish` (step 4) succeeded after `account_index` was generated.  

#### **Unresolved Cases**  
- **Alternative Paths**: If `source_rows` were already present in `starting_stock` (e.g., via `account_expanded` or `period_expanded`), `expand_group` might be unnecessary.  
- **Tool Redundancy**: The `expand_account` or `expand_period` tools could theoretically unlock `source_rows` in other contexts, but this trajectory does not test those scenarios.  

#### **Excluded Possibilities**  
- **Irreversible Failure**: The evidence rules out scenarios where `index_accounts` is applied without `source_rows` (as seen in step 3’s success).  
- **Over-Expansion**: Expanding non-outermost groups (e.g., nested accounts) is invalid, but this trajectory only expands `store` (outermost).  

#### **Limitations**  
- **Single-Instance Scope**: This rule applies to the specific case where `source_rows` are absent. A broader "always" rule cannot be inferred without additional trajectories.  
- **Resource Constraints**: The example used 4 calls (vs. the theoretical minimum of 2), but resource limits (e.g., work units) may influence step ordering.  

**Citation**: Trajectory R09 (step 2–4) demonstrates the necessity of `expand_group` to unlock `source_rows` for `index_accounts`.

## Workflow
1. **Expand Store Group**: [reuse skill: expand-group | when: expand store group | provides: store_expanded]  
2. **Index Accounts**: Apply `index_accounts` to generate `account_index` using `source_rows` unlocked by `store_expanded`.  
3. **Publish Deliverable**: Use `publish` to submit the worksheet once `account_index` is created.  

## Constraints / Guardrails
- **Group Type Specification**: Must explicitly specify `store` as the group type when reusing `expand-group`.  
- **Outermost Group Requirement**: The `store` group must be the outermost remaining group to avoid voiding the candidate.  
- **Prerequisite Check**: Assumes `store_expanded` is missing from `available_outputs`; if present, this skill is unnecessary.  

## Output
- `account_index` generated via `index_accounts` after `store_expanded` is available.  
- `store_expanded` added to `available_outputs` through the `expand-group` skill.
