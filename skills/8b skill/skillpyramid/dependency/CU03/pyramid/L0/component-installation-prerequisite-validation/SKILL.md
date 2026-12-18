---
name: component-installation-prerequisite-validation
description: |
  Validates component prerequisites before installation using inspect and single-use constraints
---

# Component Installation with Prerequisite Validation

## Purpose  
Validates prerequisites for installing supplier-locked components, ensuring no irreversible failures due to missing dependencies.

## When to Use  
Use this skill when installing any component (e.g., export, font, layout) that requires prerequisite validation before installation. It applies to all component-specific workflows that must check `available_outputs` and adhere to the single-use installation rule.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The specific tool (e.g., `install_export`, `install_font`) for the target component.  
- `required_output`: The output produced by the installation (e.g., `export_ready`, `font_ready`).  

## Workflow  
1. **Inspect Prerequisites**: Use `inspect` to verify `available_outputs` and confirm all prerequisites for the target component are met.  
2. **Validate Dependencies**: Ensure no missing_processing_prerequisite errors exist. If prerequisites are unmet, the installation voids the image.  
3. **Install Component**: Execute the supplier-locked installation tool (e.g., `install_export`) to produce the required output (e.g., `export_ready`).  
4. **Handle Failures**: If prerequisites are missing, the installation fails irreversibly. Restart the workflow to address missing dependencies.  

## Verification  
- Confirm the target output (e.g., `export_ready`, `font_ready`) is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures.  
- **No Redundant Installations**: Only install components explicitly required for the target output.  

## Output  
- The required output (e.g., `export_ready`, `font_ready`) produced by the installed component.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.

[reuse skill: component-installation-prerequisite-validation | when: prerequisite validation required | provides: prerequisite validation for component installations]
