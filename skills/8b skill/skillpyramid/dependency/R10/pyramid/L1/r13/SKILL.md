---
name: dependency-r10-r13
description: |
  Provisional Skill: Account Expansion Prerequisite with Reuse
---

### Provisional Skill: Account Expansion Prerequisite with Reuse  
**Purpose**  
Expand an account group and finalize with publication using a reusable atomic operation, ensuring prerequisite checks are handled externally.

**When to Use**  
When the deliverable requires direct expansion of the account group (`account_expanded`) and the `account_index` prerequisite is already validated by a higher-level workflow.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- Guaranteed presence of `account_index` (validated by caller)  
- No unexpanded period/store groups or missing dictionary attachments  

**Workflow**  
1. **Reuse Atomic Operation**:  
   [reuse skill: expand-group-and-publish | when: account expansion required | provides: account_expanded]  
   - Delegate group expansion and publication to the shared atomic skill.  

**Verification**  
Confirm `account_expanded` appears in `available_outputs` after the reuse operation completes. Publication succeeds only if the expanded output is valid and no unmet prerequisites exist for the deliverable.

**Constraints / Guardrails**  
- **Prerequisite Assurance**: Assumes `account_index` is already present and valid.  
- **Single Expansion Only**: This operation is strictly for expanding one group.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `account_expanded` output and a finalized worksheet ready for submission.
