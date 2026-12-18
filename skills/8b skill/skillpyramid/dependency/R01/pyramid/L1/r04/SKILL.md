---
name: dependency-r01-r04
description: |
  Provisional Skill: Dictionary Attachment with Group Expansion
---

# Provisional Skill: Dictionary Attachment with Group Expansion  
**Supported Rule**: When the required output is `dictionary_attached` and the starting_stock includes `account_index`, the operation `load_dictionary` must be executed to fulfill the deliverable. This is confirmed by the trajectory where `load_dictionary` directly produced the required output, enabling successful publication.  

**Observations**:  
- The initial worksheet lacked `dictionary_attached`, but after `load_dictionary` (Step 2), it became available.  
- The terminal outcome validated the submission (`publication_accepted`) only after `dictionary_attached` was present.  
- Inspections (Steps 1 and 3) confirmed the state transitions, but no other operations (e.g., expansions, mappings) were needed for this specific task.  

**Untested Possibility**: Could `dictionary_attached` be achieved without `load_dictionary`?  
- **Evidence Rules Out**: The trajectory explicitly shows `load_dictionary` as the sole path to produce `dictionary_attached`. No alternative tool or step in the toolset achieves this output.  

**Alternative Explanations**:  
- If the required output were different (e.g., `store_totals`), other tools like `aggregate` or `expand_store` might be necessary.  
- The sequence of inspections and publication is critical to ensure the worksheet meets the deliverable criteria before submission.  

**Applicability**: This rule applies only to work orders requiring `dictionary_attached` as the deliverable, with `account_index` in starting_stock. Other cases may need different processing steps.

## Purpose
Attach the account dictionary to the worksheet using group expansion and dictionary loading.

## When to Use
When the deliverable requires `dictionary_attached` and the base worksheet contains `account_index`.

## Inputs / Expected Context
- `available_outputs` must not include `dictionary_attached`.
- `starting_stock` must include `account_index`.

## Workflow
1. **Expand Account Group**: [reuse skill: expand-group | when: account expansion required | provides: account_expanded]  
   - Expand the account group using `expand_account` to ensure prerequisites for dictionary attachment.  
2. **Load Dictionary**: Execute `load_dictionary` to produce `dictionary_attached` from `account_index`.  
3. **Verify Availability**: Confirm `dictionary_attached` appears in `available_outputs` via `inspect`.  
4. **Publish**: Submit the worksheet for delivery once `dictionary_attached` is confirmed.  

## Verification
Check that `dictionary_attached` is present in `available_outputs` and matches the deliverable requirements.

## Constraints / Guardrails
- **Prerequisite Check**: Ensure `account_index` is present in `starting_stock` before expansion.  
- **No Redundancy**: Reapplying `expand_*` on an already expanded group voids the candidate.  
- **Single Use**: `load_dictionary` must be used exactly once per deliverable.  

## Output
The `dictionary_attached` output as a standalone capability.
