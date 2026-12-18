---
name: dependency-cu03-cu03-r02
description: |
  Installs export component with prerequisite validation using shared installation pattern
---

# Export Installation with Prerequisite Validation

## Purpose  
Installs the `export_ready` component while validating prerequisites, ensuring no irreversible failures due to missing dependencies.

## When to Use  
Use this skill when installing the `export_ready` component after verifying all required prerequisites are met. It applies to workflows requiring explicit export installation with dependency validation.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The `install_export` tool for the target component.  
- `required_output`: The `export_ready` output produced by the installation.  

## Workflow  
1. **Reuse Shared Validation**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_export | provides: prerequisite validation]  
   Use the shared skill to validate prerequisites, inspect `available_outputs`, and ensure no missing_processing_prerequisite errors.  

2. **Install Export**:  
   Execute `install_export` to produce `export_ready`.  
   If prerequisites are missing, the installation fails irreversibly. Restart the workflow to address missing dependencies.  

## Verification  
- Confirm `export_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `export_ready` with missing prerequisites voids the image and ends the order.  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures.  
- **No Redundant Installations**: Only install `export_ready` if explicitly required for the task.  

## Output  
- The `export_ready` output produced by the installed component.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
