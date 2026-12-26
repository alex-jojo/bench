---
name: dependency-w08-r17
description: |
  Packaging-Station Output Dependency with treat_core Integration
---

### Packaging-Station Output Dependency  
**Purpose**  
Ensure packaging operations include treat_core production as a prerequisite for downstream dependencies.

**When to Use**  
Valid when packaging requires treat_core integration before final assembly steps.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- Requires `tune_unit` for final packaging, inferred from prior failures.  

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. Inspect available_outputs to confirm `output:treat_core` is present.  
3. [reuse skill: dependency-w08-r03 | when: activate_joint required | provides: activate_joint]  
4. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
5. [reuse skill: dependency-w08-r02 | when: form_core required | provides: form_core]  
6. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
7. [reuse skill: dependency-w08-r09 | when: calibrate_bench required | provides: calibrate_bench]  
8. [reuse skill: dependency-w08-r07 | when: tune_unit required | provides: tune_unit]  
9. [reuse skill: dependency-w08-r08 | when: package_unit required | provides: package_unit]  
10. Inspect available_outputs to confirm `output:package_unit` is present.  
11. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:treat_core` and `output:package_unit` are in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur for treat_core or package_unit.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for treat_core.  
- Repeating treat_core or package_unit when already present causes `candidate_void` failure.  
- All operations must be executed in sequence to maintain prerequisite dependencies.

**Output**  
- `output:package_unit` produced via integrated treat_core workflow.
