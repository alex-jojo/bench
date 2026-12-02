---
name: dependency-r01-r18
description: |
  Expand account group and publish when account_expanded is required
---

### Expand Account and Publish

**Purpose**  
Execute the account-specific expansion workflow by reusing the generalized `expand-group-publish` skill, ensuring `account_expanded` is generated and published when required.

**When to Use**  
Use this skill when the deliverable explicitly requires `account_expanded` as the sole output, and no additional mapping or aggregation steps are needed. It delegates to the generalized `expand-group-publish` skill for consistent group expansion and publication.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The deliverable must require `account_expanded` as the sole output.  
- No prior expansions of `period` or `store` groups are needed.  

**Workflow**  
1. **Reuse Generalized Skill**:  
   [reuse skill: expand-group-publish | when: account group required | provides: expand account and publish]  
   This step expands the `account` group and publishes the worksheet, fulfilling the deliverable.  

**Verification**  
- Confirm `account_expanded` appears in `available_outputs`.  
- Validate publication success with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Specificity**: Only valid for `account_expanded` deliverables. Other group types are unsupported.  
- **No Redundancy**: Ensure `account_expanded` is not already present in `available_outputs` to avoid duplicate operations.  
- **No Additional Steps**: This skill must be used alone when `account_expanded` is the sole required output.  

**Output**  
- The `account_expanded` group key is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
