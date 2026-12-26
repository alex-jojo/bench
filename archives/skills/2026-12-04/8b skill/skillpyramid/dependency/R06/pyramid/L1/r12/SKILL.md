---
name: dependency-r06-r12
description: |
  Provisional Skill: Prerequisite Dependency for `index_accounts` with direct group expansion
---

### Provisional Skill: Prerequisite Dependency for `index_accounts`  
**Supported Rule**: The `index_accounts` tool requires the `dictionary_attached` output to be present before it can execute successfully. This rule applies when the `index_accounts` step fails with a candidate void, and the `dictionary_attached` output is absent from the worksheet.  

**Applicability**: This rule applies when the `index_accounts` step fails (candidate voided) despite prior steps expanding `period_expanded`, `store_expanded`, and exposing `source_rows`.  

**Observations**:  
- In trajectory **R12**, the `index_accounts` step failed (candidate voided) despite prior steps expanding `period_expanded`, `store_expanded`, and exposing `source_rows`.  
- The `dictionary_attached` output was never generated, as it was listed as initially missing and no `load_dictionary` tool was invoked.  
- The failure rules out the possibility that `index_accounts` could succeed without the dictionary, implying a dependency on `dictionary_attached`.  

**Unresolved Cases**:  
- The failure could also stem from missing prerequisites like `mapped_rows` or incomplete data in `source_rows`, which were not tested in this trajectory.  
- The order of operations (e.g., `expand_store` before `load_dictionary`) may influence success, but this requires further validation.  

**Caveat**: This rule is provisional and applies only to the specific failure pattern observed in **R12**. It does not establish a universal dependency for all instances.  

## Workflow
1. [reuse skill: direct-group-expansion | when: group expansion required | provides: expanded group output]  
   - Apply the `direct-group-expansion` skill to expand the required group (account, period, or store) based on deliverable requirements.  
2. Verify the expanded group output (e.g., `account_expanded`, `period_expanded`, or `store_expanded`) is available in `available_outputs`.  
3. Ensure `dictionary_attached` is present before invoking `index_accounts`.  
4. Publish the worksheet if the deliverable is satisfied by the expanded group alone.  

## Constraints / Guardrails
- **Single-use processing**: Applying the expansion tool again after the output is available voids the candidate.  
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.  
- **No intermediate steps**: This operation bypasses indexing, mapping, or aggregation unless explicitly required by the deliverable.  
- **Dictionary dependency**: `dictionary_attached` must be present for account-related operations.
