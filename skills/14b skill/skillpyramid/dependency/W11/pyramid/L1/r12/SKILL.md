---
name: dependency-w11-r12
description: |
  Shaped Joint Production Prerequisites with Validation
---

# Shaped Joint Production Prerequisites with Validation

## Purpose  
Ensure prerequisites for producing `output:shape_joint` are validated through a shared atomic capability before executing the shaping step, avoiding irreversible failures.

## When to Use  
When targeting `output:shape_joint` in work orders where prior steps include `form_core` and `assemble_unit`, but prerequisites are unmet or unverified.

## Inputs / Expected Context  
- Current `available_outputs` (from `inspect`)  
- Target processing step (`shape_joint`)  
- Starting stock status (e.g., `form_core`, `assemble_unit` completed)  

## Workflow  
1. [reuse skill: validate-processing-prerequisites | when: prerequisite check | provides: confirmed inputs]  
2. Proceed with `shape_joint` only after validation confirms all inputs are satisfied.  

## Verification  
- Confirm `output:shape_joint` dependencies are validated via `validate-processing-prerequisites`.  
- Ensure no redundant operations are executed (e.g., no repeated `form_core`).  

## Constraints / Guardrails  
- Do not execute `shape_joint` without prior validation of all dependencies.  
- Reusing `validate-processing-prerequisites` ensures compliance with irreversible failure prevention rules.  

## Output  
A confirmed state where `shape_joint` prerequisites are validated through the shared skill, enabling safe execution.
