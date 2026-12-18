---
name: dependency-cu03-cu03-r05
description: |
  Skill: Direct Component Installation for Required Output with Prerequisite Validation
---

# Skill: Direct Component Installation for Required Output  
## Purpose  
Installs components directly required for the target output while reusing the shared prerequisite validation mechanism.  

## When to Use  
Use this skill when installing a component (e.g., `install_glyph`) that directly produces the required output (`glyph_ready`). It applies when no intermediate components (like `runtime_ready`) are needed and prerequisite validation has already been handled by the shared skill.  

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The specific tool (e.g., `install_glyph`) for the target component.  
- `required_output`: The output produced by the installation (e.g., `glyph_ready`).  

## Workflow  
1. **Reuse Prerequisite Validation**: Use `[reuse skill: component-installation-prerequisite-validation | when: install_glyph | provides: prerequisite-checked installation]` to validate prerequisites before installation.  
2. **Install Component**: Execute the supplier-locked installation tool (e.g., `install_glyph`) to produce the required output (e.g., `glyph_ready`).  
3. **Submit if Complete**: Submit the work image when all required outputs (e.g., `glyph_ready`) are ready.  

## Verification  
- Confirm the target output (e.g., `glyph_ready`) is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.  
- **No Redundant Installations**: Only install components explicitly required for the target output.  

## Output  
- The required output (e.g., `glyph_ready`) produced by the installed component.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
