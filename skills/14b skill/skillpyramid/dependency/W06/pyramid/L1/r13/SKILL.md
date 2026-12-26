---
name: dependency-w06-r13
description: |
  Assemble-Unit Prerequisites with Form-Core Delegation
---

### Assemble-Unit Prerequisites with Form-Core Delegation

**Observed Conditions:**  
The attempt to execute `assemble_unit` failed with a "missing_processing_prerequisite" error after completing `calibrate_bench` and `treat_core`. The starting stock included `output:activate_joint` and `output:shape_joint`, but no `output:form_core` or `output:package_unit`. The failure suggests that `assemble_unit` requires inputs not yet produced (e.g., `form_core` or `package_unit`), which were untested in this trajectory.

**Supported Rules:**  
- `assemble_unit` likely depends on unmet prerequisites (e.g., `form_core` or `package_unit`) not present in the starting stock or completed steps.  
- `treat_core` and `calibrate_bench` alone are insufficient for `assemble_unit` acceptance.  

**Workflow**  
1. [reuse skill: form-core-output | when: missing `output:form_core` | provides: `output:form_core`]  
2. Execute `assemble_unit` after confirming `output:form_core` is available.  

**Verification**  
Check `available_outputs` after processing to confirm `output:form_core` is present and `assemble_unit` completes without errors.

**Constraints / Guardrails**  
- Reusing `form-core-output` consumes 1 work unit.  
- Single-use operation: Repeating `form_core` after completion will scrap the workpiece.  

**Output**  
`output:form_core` produced by the core-forming station (via reuse reference) and `assemble_unit` execution readiness.
