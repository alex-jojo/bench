---
name: dependency-w11-r13
description: |
  Core Formation Prerequisite for Assembly
---

# Core Formation Prerequisite for Assembly

## Purpose  
Delegate prerequisite validation for `assemble_unit` to the shared `validate-processing-prerequisites` skill, ensuring `output:form_core` is available before execution.

## When to Use  
Before executing `assemble_unit` when the starting stock does not include `output:form_core` and the acceptance rule requires it as an input.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Target processing step: `assemble_unit`  
- Required input: `output:form_core`  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: before executing `assemble_unit` | provides: prerequisite validation for `output:form_core`]  
2. Proceed with `assemble_unit` execution, relying on validation confirmation.  

## Verification  
- `inspect` confirms `output:form_core` is explicitly listed in `available_outputs` before `assemble_unit` execution.  
- No redundant operations are attempted, preventing workpiece scrapping.  

## Constraints / Guardrails  
- `assemble_unit` must not be executed if `output:form_core` is missing.  
- Reuse reference must be called before any processing step dependent on prior outputs.  

## Output  
A confirmed state where `output:form_core` is available, enabling safe execution of `assemble_unit` without irreversible failure.
