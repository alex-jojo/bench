---
name: dependency-cu03-cu03-r08
description: |
  Installs target components with prerequisite validation using shared atomic skill
---

# Component Installation Order and Prerequisite Validation

## Purpose  
Installs target components (e.g., `layout_ready`) while reusing a shared atomic skill for prerequisite validation and installation.

## When to Use  
Use this skill when installing components that require prerequisite validation, such as `layout_ready`, while avoiding unnecessary installations of unrelated components like `raster_ready` or `preview_ready`.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The specific tool (e.g., `install_layout`) for the target component.  
- `required_output`: The output produced by the installation (e.g., `layout_ready`).  

## Workflow  
1. **Reuse Shared Validation**: [reuse skill: component-installation-prerequisite-validation | when: installing component with prerequisites | provides: prerequisite validation and installation]  
2. **Prioritize Target Output**: Focus on installing the required output (`layout_ready`) while skipping non-essential components to prevent irreversible failures.  
3. **Handle Failures**: If prerequisites are missing, restart the workflow to address dependencies before attempting installation.  

## Verification  
- Confirm the target output (e.g., `layout_ready`) is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.  
- **No Redundant Installations**: Only install components explicitly required for the target output.  
- **Dependency Hierarchy**: Avoid installing components after the target output is achieved to prevent unintended failures.  

## Output  
- The required output (e.g., `layout_ready`) produced by the installed component.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
