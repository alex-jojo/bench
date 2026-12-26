---
name: component-installation-dependency-validation-and-ordering
description: |
  Validate component installation dependencies and prerequisites, and determine the correct installation order to achieve target outputs without voiding the work image.
---

# Component Installation Dependency Validation and Ordering  

## Purpose  
Provide a systematic framework for validating component dependencies and prerequisites, and determining the correct installation sequence to achieve target outputs while avoiding irreversible failures.  

## When to Use  
When installing components with sequential dependencies (e.g., Runtime → Glyph → Font → Text → Layout → PDF → Export → Preview) or when prerequisite validation is necessary to avoid irreversible failures.  

## Inputs / Expected Context  
- `available_outputs` (current state of installed components)  
- `required_output` (target component to install, e.g., `export_ready`, `pdf_ready`, `text_ready`, `preview_ready`)  
- `starting_stock` (pre-installed components)  
- `work_units` (remaining resource budget)  

## Workflow  
1. **Inspect** the current `available_outputs` and `starting_stock` to identify missing prerequisites for the target component.  
2. **Validate dependencies** by checking if all required components for the target are already installed or need installation.  
3. **Install missing prerequisites** in the correct order, ensuring no component is installed with unmet dependencies.  
4. **Submit** only when all required outputs are confirmed ready and no further installations are needed.  

## Verification  
- Confirm `required_output` is in `available_outputs` after installation.  
- Ensure no irreversible failures occurred during installation.  

## Constraints / Guardrails  
- Never install a component with unmet prerequisites (avoids voiding the image).  
- Reuse existing outputs from `starting_stock` to minimize calls.  
- Submit immediately after achieving the target component to avoid unnecessary installations.  

## Output  
A work image with the target component (`required_output`) ready and no irreversible failures.
