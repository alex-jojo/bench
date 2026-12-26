---
name: dependency-w09-r12
description: |
  Provisional Skill: **Shape Joint Requires Activation and Core Treatment**
---

### Provisional Skill: **Shape Joint Requires Activation and Core Treatment**

**Purpose**  
Execute the core-treatment process and shape a joint after activation, ensuring all prerequisites are met for successful joint shaping.

**When to Use**  
- When `output:treat_core` is required as a prerequisite for `form_core` or standalone production.  
- When `output:shape_joint` must be produced after `activate_joint` and core treatment.  

**Inputs / Expected Context**  
- Starting stock must include any required prerequisites for `treat_core` (if applicable).  
- `output:treat_core` must be available before executing `activate_joint` and `shape_joint`.  

**Workflow**  
1. **Run `treat-core-operation`** to produce `output:treat_core` (reuse skill: treat-core-operation | when: core treatment required | provides: treated core).  
2. **Execute `activate_joint`** to generate `output:activate_joint`.  
3. **Run `shape_joint`** using the activated joint to produce `output:shape_joint`.  
4. **Verify outputs** via inspection to confirm `output:treat_core`, `output:activate_joint`, and `output:shape_joint` are available.  

**Verification**  
- Confirm `output:treat_core` is in `available_outputs` after `treat-core-operation`.  
- Ensure `output:activate_joint` and `output:shape_joint` are recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating any operation after success scraps the workpiece.  
- Prerequisite enforcement: `treat_core` must be completed before `activate_joint` and `shape_joint`.  

**Output**  
- `output:shape_joint` produced via joint-shaping station, with `output:treat_core` and `output:activate_joint` as prerequisites.
