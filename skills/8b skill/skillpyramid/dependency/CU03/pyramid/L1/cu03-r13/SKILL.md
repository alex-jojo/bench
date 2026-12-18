---
name: component-installation-sequence-print-readiness
description: |
  Installs the `print_ready` component and submits the work order when all required outputs are installed, using shared prerequisite validation logic.
---

# Component Installation Sequence for Print Readiness

## Purpose  
Installs the `print_ready` component and submits the work order when all required outputs are installed, using shared prerequisite validation logic.

## When to Use  
Use this skill when the required output is explicitly `print_ready` and no explicit dependencies exist between components. It applies to workflows where print readiness is the sole target output.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The `install_print` tool for the `print_ready` component.  
- `required_output`: The `print_ready` output produced by the installation.  

## Workflow  
1. **Validate Prerequisites**: [reuse skill: component-installation-prerequisite-validation | when: install_print | provides: prerequisite validation]  
2. **Install Print Component**: Execute `install_print` to produce `print_ready`.  
3. **Submit Installation**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.  

## Verification  
- Confirm `print_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `print_ready` with missing prerequisites voids the image and ends the order.  
- **No Redundant Installations**: Only install components explicitly required for `print_ready`.  

## Output  
- The `print_ready` component produced by the installed `print` tool.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
