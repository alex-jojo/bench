---
name: dependency-w10-r11
description: |
  Delegated Core Formation and Assembly Prerequisite
---

### Delegated Core Formation and Assembly Prerequisite

**Observed Conditions**  
This skill delegates to the shared atomic capability `core-formation-and-assembly-prerequisites` to ensure foundational outputs `output:form_core` and `output:assemble_unit` are available through standardized processing. This replaces prior ad-hoc implementation of core formation logic.

**Applicability**  
This skill applies to tasks requiring `output:form_core` as a prerequisite, relying on the shared atomic capability to guarantee its availability through standardized processing.

**Workflow**  
[reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly required | provides: `output:form_core`, `output:assemble_unit`]

**Verification**  
- Confirm `output:form_core` and `output:assemble_unit` are present in `available_outputs` after reuse execution  
- Ensure no work-unit exhaustion or irreversible failures occurred during shared-skill execution  

**Constraints / Guardrails**  
- Cannot be used if `output:form_core` or `output:assemble_unit` are already present in starting stock  
- Must be executed before any downstream workflows dependent on these outputs  
- Cannot be combined with alternative core-formation implementations in the same work order  

## Output
- `output:form_core` (formed core)  
- `output:assemble_unit` (assembly-station output)
