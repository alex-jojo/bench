---
name: dependency-r10-r14
description: |
  Provisional Skill: **Avoid Redundant Dictionary Loading with Group Expansion**
---

### Provisional Skill: **Avoid Redundant Dictionary Loading with Group Expansion**  
**Purpose**  
Prevent redundant dictionary loading by checking for existing `dictionary_attached` output and delegate group expansion to a reusable atomic operation.

**When to Use**  
When the workflow requires attaching an account dictionary but `dictionary_attached` is already present in `available_outputs`, or when expanding a grouping key (store, period, or account) as part of the deliverable.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand (optional)  
- Presence of `dictionary_attached` in `available_outputs` (from starting stock or prior operations)  

**Workflow**  
1. **Check for Dictionary Attachment**:  
   - If `dictionary_attached` is already in `available_outputs`, skip `load_dictionary` to avoid irreversible failure.  
2. **Expand Group**:  
   - [reuse skill: expand-group-and-publish | when: group expansion required | provides: expanded group output]  
     - The shared operation handles expansion of `store`, `period`, or `account` groups.  
3. **Publish**: Finalize the worksheet with `publish` once the expanded group (if applicable) and dictionary status are validated.  

**Verification**  
Confirm `dictionary_attached` exists in `available_outputs` before attempting `load_dictionary`. If group expansion is required, ensure the expanded group output (e.g., `store_expanded`) is valid and publication succeeds without irreversible failures.  

**Constraints / Guardrails**  
- **Dictionary Redundancy**: Cannot reload `load_dictionary` if `dictionary_attached` is already present.  
- **Group Expansion Dependency**: Must use the `expand-group-and-publish` skill for atomic execution of group expansions.  
- **Irreversible Publication**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
- Validated `dictionary_attached` status  
- Expanded group output (if applicable) from `expand-group-and-publish`  
- Finalized worksheet ready for submission
