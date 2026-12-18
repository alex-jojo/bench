---
name: dependency-cu03-cu03-r01
description: |
  Installs Export component using shared prerequisite validation workflow
---

# Export Installation Sequence  

## Purpose  
Installs the Export component with prerequisite validation to ensure successful execution.  

## When to Use  
Use this skill when installing the Export component (`install_export`) and requiring prerequisite validation before installation.  

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The `install_export` tool for the Export component.  
- `required_output`: The `export_ready` output produced by the installation.  

## Workflow  
1. [reuse skill: component-installation-prerequisite-validation | when: install_export | provides: export_ready]  
2. Submit installation with `export_ready` as the required output  

## Verification  
- Confirm `export_ready` is in `available_outputs` after successful installation  
- Ensure no prerequisite violations occurred during the installation process  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures  
- **No Redundant Installations**: Only install components explicitly required for the target output  

## Output  
- The `export_ready` output produced by the installed Export component  
- A valid `available_outputs` list with no missing_processing_prerequisite errors
