---
name: component-installation-dependency-management
description: |
  Manage sequential component installations with prerequisite dependencies, ensuring valid order and reuse of existing outputs
---

# Component Installation Dependency Management  

## Purpose  
Coordinate sequential component installations by validating prerequisites, reusing existing outputs, and submitting only when all required outputs are explicitly ready.  

## When to Use  
When installing components that require implicit or explicit dependencies (e.g., export depends on layout, which depends on text, etc.).  

## Inputs / Expected Context  
- `available_outputs` list showing current image state  
- `required_output` specifying the target component to install  
- `starting_stock` indicating pre-installed components  

## Workflow  
1. Use `inspect` to identify missing prerequisites for the `required_output`.  
2. Install components in topological order, prioritizing dependencies first (e.g., runtime → glyph → font → text → layout → pdf → export).  
3. Reuse existing outputs in `starting_stock` to avoid redundant installations.  
4. Submit via `submit_installation` only when `required_output` and all dependent components are confirmed in `available_outputs`.  

## Verification  
Confirm that all components in the dependency chain are present in `available_outputs` before submission.  

## Constraints / Guardrails  
- Installing a component with unmet prerequisites voids the image.  
- Submit only after all required outputs are explicitly ready.  
- Reordering independent legal installations may still succeed but risks voiding the image if dependencies are violated.  

## Output  
A completed work image with all required outputs ready for submission.
