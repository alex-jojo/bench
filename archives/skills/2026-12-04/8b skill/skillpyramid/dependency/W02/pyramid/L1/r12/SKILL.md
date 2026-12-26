---
name: dependency-w02-r12
description: |
  Skill: Shaped Joint Production Requires Activated Joint with Sequential Validation
---

### Skill: Shaped Joint Production Requires Activated Joint with Sequential Validation  
**Supported Rules**:  
[reuse skill: sequential-prerequisite-validation | when: check prerequisites | provides: sequential validation]  
- The prerequisite `output:activate_joint` must be validated through sequential processing before producing `output:shape_joint`.  
- `output:calibrate_bench` and `output:form_core` are independent of the shaped joint output and do not directly enable it.  
- The failure in the trajectory (step 4) confirms that `output:shape_joint` cannot be processed without `output:activate_joint`.  

**Applicability**:  
This rule applies to work orders targeting `output:shape_joint` where the starting stock includes `output:treat_core` but not `output:activate_joint`.  

**Unresolved Cases**:  
- The role of `output:treat_core` in enabling `output:shape_joint` remains untested.  
- Alternative dependencies (e.g., `output:assemble_unit` or `output:tune_unit`) could theoretically be required but are not ruled out by this evidence.  

**Observations**:  
- The trajectory failed at step 4 due to a missing prerequisite for `shape_joint`, explicitly linked to the absence of `activate_joint`.  
- `calibrate_bench` and `form_core` were completed but did not resolve the dependency gap for `shape_joint`.  

**Caveats**:  
A single failure does not establish an "always" rule. Further testing is required to validate whether `activate_joint` is universally necessary or if other conditions (e.g., resource constraints) could override it.
