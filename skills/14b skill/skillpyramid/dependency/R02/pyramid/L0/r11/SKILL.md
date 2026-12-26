---
name: dependency-r02-r11
description: |
  Provisional Skill: Store Expansion Dependency on Mapping
---

### Provisional Skill: Store Expansion Dependency on Mapping

**Supported Rule**:  
Expanding the store group (`expand_store`) requires the presence of `mapped_rows` (produced by `map_lines`). In trajectory **R11**, the attempt to call `expand_store` failed immediately, voiding the candidate. This indicates that `mapped_rows` was missing as a prerequisite, which is necessary for valid store expansion.

**Applicability**:  
- **Untested Possibility**: If `map_lines` had been executed first to produce `mapped_rows`, `expand_store` might have succeeded.  
- **Evidence-Ruled-Out Case**: The failure of `expand_store` confirms that it cannot be applied without prior mapping. The trajectory shows that `mapped_rows` was not available in the worksheet at the time of expansion, invalidating the operation.

**Unresolved Cases**:  
- Whether other prerequisites (e.g., `period_expanded` or `account_expanded`) might also be required for `expand_store` is untested here.  
- The trajectory does not clarify if `source_rows` (a dependency for `map_lines`) was missing or already present in the base worksheet.  

**Actionable Insight**:  
Always verify that `mapped_rows` exists before invoking `expand_store`. In this case, the failure highlights the need to prioritize `map_lines` in the workflow.  

**Cited Evidence**:  
- Trajectory **R11** step 4: `expand_store` caused irreversible failure due to missing prerequisites.  
- Available outputs at step 4 lacked `mapped_rows`, confirming the dependency.
