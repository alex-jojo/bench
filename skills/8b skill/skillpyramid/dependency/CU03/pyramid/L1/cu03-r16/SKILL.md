---
name: raster-installation-with-dependency-awareness
description: |
  Installs raster component with dependency-aware workflow using shared prerequisite validation
---

# Raster Installation with Dependency Awareness

## Purpose  
Installs the raster component (`raster_ready`) by sequentially installing prerequisite components (`glyph`, `font`, `text`, `layout`) while leveraging shared prerequisite validation logic.

## When to Use  
Use this skill when installing the `raster_ready` output, requiring sequential installation of `glyph`, `font`, `text`, and `layout` components. It applies to workflows where dependency awareness is critical to avoid irreversible failures.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `runtime_ready`: Retained supplied output from `starting_stock`.  
- `install_tool`: Specific tool for target component (e.g., `install_raster`).  

## Workflow  
1. **Reuse Prerequisite Validation**:  
   ```text
   [reuse skill: component-installation-prerequisite-validation | when: installing raster | provides: prerequisite checks]
   ```  
   Validate that `glyph`, `font`, `text`, and `layout` are installed before proceeding.  
2. **Install Raster Component**: Execute `install_raster` to produce `raster_ready`.  
3. **Avoid Non-Essential Steps**: Do not install `preview` or other unrelated components to prevent voiding the image.  

## Verification  
- Confirm `raster_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the workflow.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `raster` with missing prerequisites voids the image.  
- **Dependency Chain**: Must install `glyph`, `font`, `text`, and `layout` in sequence.  
- **No Redundant Installations**: Only install components explicitly required for `raster_ready`.  

## Output  
- `raster_ready` produced by `install_raster`.  
- Valid `available_outputs` list with no missing_processing_prerequisite errors.
