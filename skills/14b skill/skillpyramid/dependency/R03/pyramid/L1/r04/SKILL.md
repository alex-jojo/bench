---
name: dependency-r03-r04
description: |
  Skill: Generate Account Index for Handoff using [reuse skill: index-accounts | when: account index needed | provides: account_index]
---

### Skill: Generate Account Index for Handoff

**Supported Rule**:  
When the deliverable requires the `account_index` output, delegate to the local [reuse skill: index-accounts | when: account index needed | provides: account_index] atomic capability. This ensures the required output is produced in one processing step, enabling publication once the index is available.

**Applicability**:  
- **Observed Conditions**: The `account_index` was generated via `index_accounts` in trajectory R04. Inspection confirmed its availability before publication.  
- **Dependencies**: `dictionary_attached` must be present (handled by `load_dictionary` prerequisite). No prior expansions or mappings were needed, as the supplier’s batch already included the base worksheet.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index_accounts` fail if the dictionary is incomplete? (Not ruled out here; no error was observed.)  
- **Alternative Explanations**: Other tools (e.g., `load_dictionary`) might indirectly support `index_accounts`, but this case did not require them.  

**Publication Requirement**:  
Publish only after `account_index` is confirmed in `available_outputs` via inspection.  

**Trajectory Evidence**:  
- R04: [reuse skill: index-accounts] → `account_index` → `publish` (success).  
- No redundant steps (e.g., expansions) were needed for this deliverable.  

**Note**: A single example does not confirm [reuse skill: index-accounts] is universally sufficient. Other tasks may require additional preprocessing.

## Workflow
[reuse skill: index-accounts | when: account index needed | provides: account_index output]
