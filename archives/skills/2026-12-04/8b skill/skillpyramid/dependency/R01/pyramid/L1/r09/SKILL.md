---
name: dependency-r01-r09
description: |
  Provisional Skill: Account Index Delivery via Expansion and Mapping with Reuse
---

### Provisional Skill: Account Index Delivery via Expansion and Mapping with Reuse

**Purpose**  
Produce an account index by expanding the account group and mapping lines, leveraging a reusable group expansion and publication step.

**When to Use**  
Use this skill when the target deliverable is `account_index`, and the starting_stock includes `base_worksheet`, `period_expanded`, and `store_expanded`. It reuses a shared group expansion and publication operation to streamline the workflow.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand is explicitly specified as `account`.  
- No additional grouping or mapping steps are required for the deliverable beyond the account expansion.  

**Workflow**  
1. **Expand the account group**:  
   [reuse skill: expand-group-publish | when: expand account | provides: expand account and publish]  
   - This step expands the account group using `expand_account` and publishes the worksheet, fulfilling the shared atomic operation.  

2. **Build the account index**:  
   Apply `index_accounts` to generate the `account_index` from the expanded account data.  

3. **Finalize the deliverable**:  
   The `account_index` is now available in `available_outputs`, and the worksheet is published via the shared `expand-group-publish` step.  

**Verification**  
- Confirm the `account_expanded` output is present in `available_outputs` after the reuse step.  
- Validate that `account_index` is generated and the worksheet is published with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only the `account` group is supported for expansion in this skill.  
- **No Redundancy**: This skill must be used only when the expanded account group is the sole required output for the deliverable.  
- **Prerequisite Check**: Ensure the `account` group is not already expanded in `available_outputs` to avoid redundant operations.  

**Output**  
- The `account_index` is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable via the shared `expand-group-publish` operation.
