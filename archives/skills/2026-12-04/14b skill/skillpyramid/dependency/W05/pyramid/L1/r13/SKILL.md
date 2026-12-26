---
name: dependency-w05-r13
description: |
  Assembly-Station Output Production with Prerequisite Validation
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose  
Produce `output:assemble_unit` via the assembly station after validating all required prerequisites for core formation and assembly operations.

## When to Use  
After confirming through [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations], and when `assemble_unit` is required for downstream operations.

## Inputs / Expected Context  
- Current `available_outputs` from inspection  
- Confirmation that `output:activate_joint` and `output:shape_joint` are present (validated via prerequisite check)  
- Target operation: `assemble_unit`

## Workflow  
1. **Reuse** [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations] to verify all prerequisites for `assemble_unit` are satisfied.  
2. **Run** `assemble_unit` tool to produce `output:assemble_unit`.  
3. **Confirm** successful production of `output:assemble_unit` in available outputs.  

## Verification  
- `inspect` must show `output:assemble_unit` in available outputs.  
- No `missing_processing_prerequisite` errors during execution.  

## Constraints / Guardrails  
- Requires explicit prerequisite validation before execution.  
- Fails if `output:assemble_unit` is not produced despite meeting prerequisites (e.g., tool malfunction).  

## Output  
- `output:assemble_unit` produced successfully via assembly station.
