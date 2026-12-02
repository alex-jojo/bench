---
name: dependency-r01-r01
description: |
  Expand period group and publish using shared operation
---

### Provisional Skill: Period Expansion and Publication  
**Purpose**  
Delegate period expansion and publication to the shared `expand-group-publish` skill, which abstracts the common group expansion and submission pattern.

**When to Use**  
Use this skill when the deliverable requires materializing the `period_expanded` group key and finalizing the worksheet via publication. It leverages the shared `expand-group-publish` operation for consistency.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The deliverable must explicitly require `period_expanded` as the sole output.  
- No additional grouping or mapping steps are needed for the deliverable.  

**Workflow**  
1. **Reuse shared operation**: [reuse skill: expand-group-publish | when: period group required | provides: period_expanded]  
   - This invokes the shared skill to expand the period group and publish the worksheet.  
   - The `expand-group-publish` skill handles the group expansion and submission as a single atomic step.  

**Verification**  
- Confirm `period_expanded` appears in `available_outputs`.  
- Validate publication success with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only applies to period group expansion.  
- **Sole Output Requirement**: Must be used only when `period_expanded` is the sole required output.  
- **Prerequisite Check**: Ensure the group is not already expanded in `available_outputs` to avoid redundant operations.  

**Output**  
- The `period_expanded` group key is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
