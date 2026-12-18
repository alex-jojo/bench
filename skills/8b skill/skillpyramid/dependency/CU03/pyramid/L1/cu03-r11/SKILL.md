---
name: dependency-cu03-cu03-r11
description: |
  Installs Preview component with prerequisite validation using shared installation pattern
---

# Install Preview with Prerequisite Validation

## Purpose  
Installs the Preview component after validating all required prerequisites using a shared installation pattern that ensures no irreversible failures due to missing dependencies.

## When to Use  
Use this skill when installing `preview_ready` as the final output, after ensuring all prerequisite components (Runtime, Font, Glyph, Raster, Screen) are installed using the shared installation validation pattern.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The `install_preview` tool for the target component.  
- `required_output`: The output `preview_ready` produced by the installation.  

## Workflow  
1. **Validate Prerequisites**:  
   [reuse skill: component-installation-prerequisite-validation | when: install Runtime | provides: runtime_ready]  
   [reuse skill: component-installation-prerequisite-validation | when: install Font | provides: font_ready]  
   [reuse skill: component-installation-prerequisite-validation | when: install Glyph | provides: glyph_ready]  
   [reuse skill: component-installation-prerequisite-validation | when: install Raster | provides: raster_ready]  
   [reuse skill: component-installation-prerequisite-validation | when: install Screen | provides: screen_ready]  

2. **Install Preview**:  
   [reuse skill: component-installation-prerequisite-validation | when: install Preview | provides: preview_ready]  

3. **Submit Installation**:  
   Use `submit_installation` to finalize the task after all prerequisites and the target component are installed.  

## Verification  
- Confirm `preview_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `preview_ready` with missing prerequisites voids the image and ends the order.  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures.  
- **No Redundant Installations**: Only install components explicitly required for `preview_ready`.  

## Output  
- The `preview_ready` output produced by the installed Preview component.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.
