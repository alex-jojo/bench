---
name: dependency-w05-r05
description: |
  Assembly-Station Output Production with Prerequisite Validation
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose  
Produce the `output:assemble_unit` by sequentially executing core operations with prerequisite validation to ensure successful assembly.

## When to Use  
When assembling a unit that depends on prior core operations (e.g., `treat_core`, `form_core`, `shape_joint`) and requires validation of prerequisites for each step.

## Inputs / Expected Context  
- [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
- Starting stock containing `output:activate_joint`  
- Target operation: `assemble_unit`  
- Acceptance rules for intermediate outputs (`output:treat_core`, `output:form_core`, `output:shape_joint`)  

## Workflow  
1. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
2. **Process `treat_core`** (core treatment).  
3. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
4. **Process `form_core`** (core forming).  
5. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
6. **Process `shape_joint`** (joint shaping).  
7. [reuse skill: core-formation-prerequisite-validation | when: prerequisite check needed | provides: validated prerequisites for core operations]  
8. **Execute `assemble_unit`** (assembly station).  

## Verification  
- Confirm that all intermediate outputs (`output:treat_core`, `output:form_core`, `output:shape_joint`) are available via inspection.  
- Ensure no `missing_processing_prerequisite` errors are reported during validation steps.  
- Verify `assemble_unit` execution succeeds with `finish_work_order` submission.  

## Constraints / Guardrails  
- Validation must precede each core operation to prevent irreversible failures.  
- Reordering operations (e.g., `form_core` before `treat_core`) may fail unless explicitly tested.  

## Output  
- `output:assemble_unit` produced successfully with validated prerequisites for all dependent operations.
