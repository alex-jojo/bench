---
name: dependency-w08-r13
description: |
  Skill: Assembly-Station Output Dependency with Treat Core Integration
---

### Skill: Assembly-Station Output Dependency with Treat Core Integration  
**Purpose**  
Ensure `assemble_unit` execution by explicitly producing `treat_core` and verifying all prerequisites before attempting assembly.

**When to Use**  
Valid when `assemble_unit` is required as a deliverable and prerequisites like `treat_core` must be explicitly fulfilled.

**Inputs / Expected Context**  
- Starting stock may contain `output:treat_core` (optional).  
- Requires `shape_joint` and `treat_core` outputs to be available.  
- May require additional outputs like `form_core` or `calibrate_bench` depending on workflow complexity.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: shape-joint-production | when: shape_joint required | provides: shape_joint]  
3. Inspect available_outputs to confirm `output:treat_core` and `output:shape_joint` are present.  
4. [reuse skill: assemble-unit-production | when: assemble_unit required | provides: assemble_unit]  
5. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:treat_core` and `output:shape_joint` are in `available_outputs` before `assemble_unit`.  
- Ensure no missing_processing_prerequisite errors occur during assembly step.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for `treat_core`.  
- Repeating `treat_core` when already present causes `candidate_void` failure.  
- Missing `form_core` or `calibrate_bench` may still cause prerequisite failures.  

**Output**  
- `output:assemble_unit` produced via the assemble_unit tool after fulfilling all prerequisites.
