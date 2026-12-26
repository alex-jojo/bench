---
name: dependency-w01-r13
description: |
  Skill: Assembly-Station Output Dependency with Prerequisite Processing
---

### Skill: Assembly-Station Output Dependency with Prerequisite Processing  
**Purpose**  
Execute assembly-station processing after ensuring all required prerequisites are completed through direct single-output processing.

**When to Use**  
- Target requires `output:assemble_unit`  
- Prerequisites `form_core` and `tune_unit` must be completed first  
- Starting stock lacks required inputs for assembly  

**Inputs / Expected Context**  
- Explicit target output `output:assemble_unit`  
- No pre-existing outputs for `form_core` or `tune_unit`  
- Dedicated tools `form_core`, `tune_unit`, and `assemble_unit` available  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: `form_core` required | provides: `output:form_core`]  
2. [reuse skill: direct-single-output-processing | when: `tune_unit` required | provides: `output:tune_unit`]  
3. Execute `assemble_unit` tool after prerequisites are confirmed  
4. Inspect to verify `output:assemble_unit` availability  
5. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `form_core` and `tune_unit` outputs appear in `available_outputs`  
- Ensure `assemble_unit` execution succeeds with no missing prerequisites  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable when prerequisites are explicitly required  
- Fails if prerequisites are missing or multiple outputs are needed  
- Requires standalone processing of prerequisites before assembly  

**Output**  
- `output:assemble_unit` produced by the assembly-station tool
