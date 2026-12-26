---
name: dependency-r01-r08
description: |
  Provisional Skill: **Expanding Account, Period, and Store Groups Enables Source Rows Publication**
---

### Provisional Skill: **Expanding Account, Period, and Store Groups Enables Source Rows Publication**

**Supported Rules:**  
- **Necessity of Expansions:** If the required deliverable is `source_rows`, and the worksheet contains `account_index` and `dictionary_attached` (from starting_stock), then expanding the `account`, `period`, and `store` groups is required to generate `source_rows`.  
- **Publication Timing:** Once these expansions are completed, `source_rows` becomes available for publication.  

**Observations from Trajectory R08:**  
- Expanding `period` (Step 1) and `store` (Step 2) first, followed by `account` (Step 3), resulted in `source_rows` appearing in `available_outputs` (Step 3 observation).  
- Publishing immediately after `account_expanded` was accepted (`task_success`: true, `publication_accepted`: true).  
- The sequence of expansions (period → store → account) aligns with the observed availability of `source_rows`.  

**Untested Possibilities:**  
- Could fewer expansions (e.g., only `account`) suffice? The trajectory does not test this, but the evidence shows that all three expansions were performed.  
- Could `map_lines` or `aggregate` be omitted in other cases? This trajectory skips these tools, but the deliverable (`source_rows`) was achieved without them, suggesting alternative workflows.  

**Unresolved Cases:**  
- The role of `account_index` and `dictionary_attached` in generating `source_rows` is inferred but not explicitly validated.  
- The dependency chain between expansions and `source_rows` remains unproven for other configurations (e.g., missing `dictionary_attached`).  

**Applicability:**  
This skill applies to work orders requiring `source_rows` with starting_stock including `account_index` and `dictionary_attached`. It does **not** establish an "always" rule but provides a valid path based on this instance.

### Purpose  
Perform the sequence of group expansions (period, store, account) and publication, leveraging reusable atomic operations for each expansion step.

### When to Use  
Use this skill when the deliverable requires materializing all three group keys (`period_expanded`, `store_expanded`, `account_expanded`) and finalizing the worksheet via publication. It abstracts the shared sequence of group expansions and submission.

### Inputs / Expected Context  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The starting_stock must include `account_index` and `dictionary_attached`.  
- No additional grouping or mapping steps are required for the deliverable.  

### Workflow  
1. **Expand Period**: [reuse skill: expand-group-publish | when: expand period | provides: expand group and publish]  
2. **Expand Store**: [reuse skill: expand-group-publish | when: expand store | provides: expand group and publish]  
3. **Expand Account**: [reuse skill: expand-group-publish | when: expand account | provides: expand group and publish]  

### Verification  
- Confirm `period_expanded`, `store_expanded`, and `account_expanded` are present in `available_outputs`.  
- Validate that publication succeeds with `task_success`: `true` and `publication_accepted`: `true` after each expansion.  

### Constraints / Guardrails  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported. Other group types are invalid.  
- **No Redundancy**: This skill must be used only when all three expansions are required. Additional steps (e.g., `map_lines`, `aggregate`) are not supported.  
- **Prerequisite Check**: Ensure `account_index` and `dictionary_attached` are present in starting_stock to avoid missing dependencies.  

### Output  
- The expanded group keys (`period_expanded`, `store_expanded`, `account_expanded`) are available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
