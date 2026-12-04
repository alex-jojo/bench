---
name: prerequisite-dependency-management
description: |
  Manage sequential dependencies and output validation in multi-step manufacturing workflows
---

# Prerequisite Dependency Management in Manufacturing Workflow  

## Purpose  
Ensure all operations follow required prerequisites, validate intermediate outputs, and meet acceptance rules for product delivery or completion.  

## When to Use  
When executing multi-step manufacturing processes where specific operations (e.g., `form_core`, `assemble_unit`) depend on prior outputs (e.g., `output:form_core` for `assemble_unit`) and final submission requires all required outputs to be present.  

## Inputs / Expected Context  
- Starting stock with initial materials or pre-processed outputs  
- Defined acceptance rules for target outputs (e.g., `product-orion`, `output:calibrate_bench`)  
- Tools for processing (`form_core`, `assemble_unit`, etc.), inspection, and submission  

## Workflow  
1. Identify required outputs for the target (e.g., `output:assemble_unit` requires `output:form_core`).  
2. Sequence operations to ensure prerequisites are completed before dependent steps (e.g., `form_core` → `assemble_unit`).  
3. Validate intermediate outputs via inspection after each critical step.  
4. Reuse existing outputs (e.g., `output:activate_joint` from starting_stock) to avoid redundant processing.  
5. Submit via `finish_work_order` or `deliver` only when all required outputs are confirmed in `available_outputs`.  

## Verification  
- Confirm each operation’s prerequisites are present in `available_outputs` before execution.  
- Use `inspect` to verify intermediate outputs and ensure no missing dependencies.  
- Validate final submission against the target’s acceptance rule (e.g., all required outputs for `product-orion`).  

## Constraints / Guardrails  
- Repeating or reordering completed operations scraps the workpiece.  
- Submission fails if any required output is missing, even if other steps are completed.  
- Prerequisite dependencies are strict and cannot be bypassed without invalidating the workflow.  

## Output  
A fully validated manufacturing workflow where all required outputs are generated in correct sequence, meeting acceptance rules for submission or delivery.
