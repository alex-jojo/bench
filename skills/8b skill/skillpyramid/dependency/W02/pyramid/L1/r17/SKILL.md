---
name: dependency-w02-r17
description: |
  Enforces packaging-station output dependency using sequential prerequisite validation
---

### Provisional Skill: Packaging-Station Output Dependency  
**Supported Rules**:  
- The `package_unit` tool requires all of its inputs, which are not explicitly listed in the tool's description.  
- The `assemble_unit` output is a prerequisite for `package_unit`, as it was available after step 4 but failed to complete the packaging step.  
- The terminal failure ("missing_processing_prerequisite") rules out the possibility that `package_unit` can be executed without additional steps beyond those explicitly performed (e.g., `assemble_unit`).  

**Applicability**:  
This skill applies to work orders targeting `output:package_unit`, where the starting stock includes `form_core` and `treat_core`. It assumes that `assemble_unit` is a required input for `package_unit`, but other unobserved dependencies (e.g., `tune_unit`) may exist.  

**Unresolved Cases**:  
- The exact input requirements for `package_unit` are not specified, leaving open the possibility that additional steps (e.g., calibration, tuning) are required.  
- The failure could stem from a missing prerequisite not yet identified (e.g., `tune_unit` or `calibrate_bench`), but the evidence does not confirm this.  

**Citation**:  
Step 5's failure ("candidate_voided" with "missing_processing_prerequisite") confirms that `package_unit` cannot be executed without unmet dependencies, even though `assemble_unit` was completed. This rules out the possibility that `package_unit` is standalone.

## Workflow
[reuse skill: sequential-prerequisite-validation | when: package_unit required | provides: sequential dependency enforcement]
1. **Dependency Check**: Validate that `assemble_unit` is available in available_outputs  
2. **Execution**: Attempt `package_unit` with verified prerequisites  
3. **Inspection**: Confirm `package_unit` output is generated or identify missing dependencies  

## Verification
- Confirm `assemble_unit` is present in available_outputs before attempting `package_unit`  
- Ensure `package_unit` execution is blocked until all dependencies are resolved  
- Validate that missing prerequisites trigger appropriate error states  

## Constraints / Guardrails
- **Dependency Locking**: `package_unit` cannot execute until all prerequisites are validated  
- **Error Propagation**: Missing dependencies must surface as "missing_processing_prerequisite"  
- **No Orphaned Steps**: Ensure all dependencies are explicitly tracked and enforced  
- **Tool Specificity**: Only applies to `package_unit` execution contexts
