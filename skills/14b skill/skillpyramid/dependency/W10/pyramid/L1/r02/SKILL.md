---
name: dependency-w10-r02
description: |
  Provisional Skill: Form Core Output Dependency with Prerequisite Delegation
---

### Provisional Skill: Form Core Output Dependency with Prerequisite Delegation

**Supported Rule:**  
When the target is to produce `output:form_core` and it is not already present in the starting stock, executing the `core-formation-and-assembly-prerequisites` atomic skill is required to generate the necessary output. This step must precede submission via `finish_work_order`.

**Applicability:**  
- Confirmed by the trajectory: The starting stock included `output:treat_core` but not `output:form_core`. After running `core-formation-and-assembly-prerequisites`, the required output became available, enabling successful submission.  
- The `core-formation-and-assembly-prerequisites` skill is the canonical producer of `output:form_core` and `output:assemble_unit`, making it indispensable for this target.

**Unresolved Cases:**  
- No evidence rules out the possibility of alternative workflows (e.g., if `core-formation-and-assembly-prerequisites` could be bypassed via unobserved dependencies or prior steps not logged in this instance).  
- The necessity of `core-formation-and-assembly-prerequisites` is confirmed here, but further examples would be needed to generalize this rule across all scenarios.

**Observations:**  
- The trajectory establishes that `core-formation-and-assembly-prerequisites` is a critical step when the target output is absent initially.  
- Other tools (e.g., `treat_core`, `assemble_unit`) do not produce `output:form_core`, so their use is irrelevant for this specific goal.  

## Workflow
[reuse skill: core-formation-and-assembly-prerequisites | when: required for form_core | provides: form_core]
