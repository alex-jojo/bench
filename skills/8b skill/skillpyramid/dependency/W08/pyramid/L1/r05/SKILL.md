---
name: dependency-w08-r05
description: |
  Provisional Skill: Assembly-Station Output Production Sequence
---

### Provisional Skill: Assembly-Station Output Production Sequence  
**Purpose**  
Generate `output:assemble_unit` through sequential processing of core and joint operations.

**When to Use**  
Valid when producing `output:assemble_unit` requires the full sequence of core treatment, core forming, joint activation, joint shaping, and assembly.

**Inputs / Expected Context**  
- Starting stock may contain prerequisite outputs (optional).  
- No prerequisites required for direct production.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: form-core-production | when: form_core required | provides: form_core]  
3. [reuse skill: activate-joint-production | when: activate_joint required | provides: activate_joint]  
4. [reuse skill: shape-joint-production | when: shape_joint required | provides: shape_joint]  
5. [reuse skill: assemble-unit-production | when: assemble_unit required | provides: assemble_unit]  

**Verification**  
- Confirm `output:assemble_unit` is in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur.

**Constraints / Guardrails**  
- Reusing atomic skills ensures single-use compliance.  
- Repeating any step when already present causes `candidate_void` failure.

**Output**  
- `output:assemble_unit` produced through sequential processing of core and joint operations.
