---
name: dependency-w09-r19
description: |
  Provisional Skill: Core Formation and Joint Activation Sequence with Core Treatment
---

### Provisional Skill: Core Formation and Joint Activation Sequence with Core Treatment  
**Purpose**  
Execute core treatment, formation, joint activation, and assembly steps to fulfill product-vela requirements.  

**When to Use**  
- When `output:treat_core` is required as a prerequisite for `form_core`.  
- When `form_core`, `activate_joint`, and `assemble_unit` are needed for product-vela acceptance.  

**Inputs / Expected Context**  
- No `output:treat_core` in starting stock (this skill produces it).  
- Available tools: `treat_core`, `form_core`, `activate_joint`, `assemble_unit`, `shape_joint`.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: treat_core needed | provides: treat_core]  
2. Run `form_core` to produce `output:form_core`.  
3. Run `activate_joint` to produce `output:activate_joint`.  
4. Run `assemble_unit` requiring `form_core` and `activate_joint`.  
5. Run `shape_joint` requiring `activate_joint`.  

**Verification**  
- Confirm `output:treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint` are in `available_outputs`.  
- Ensure all operations are recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating any operation after success scraps the workpiece.  
- `treat_core` must be explicitly produced; assume no starting stock for this skill.  

**Output**  
- `output:treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint` for product-vela acceptance.
