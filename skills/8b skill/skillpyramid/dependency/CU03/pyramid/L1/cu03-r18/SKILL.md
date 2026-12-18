---
name: dependency-cu03-cu03-r18
description: |
  Screen Installation with Prerequisite Validation
---

# Screen Installation with Prerequisite Validation

## Purpose  
Installs `screen_ready` while validating prerequisites using a shared component installation pattern.

## When to Use  
Use this skill when installing `screen_ready` in workflows where prerequisite validation is required. It applies to scenarios with partial installations of other components (e.g., `font_ready`, `glyph_ready`) but missing dependencies for `screen_ready`.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: `install_screen` for `screen_ready`.  
- `required_output`: `screen_ready`.  

## Workflow  
1. **Reuse Shared Validation**:  
   [reuse skill: component-installation-prerequisite-validation | when: installing screen_ready | provides: prerequisite validation]  
   Use the shared pattern to inspect `available_outputs` and validate dependencies before installation.  

2. **Install Screen Component**:  
   Execute `install_screen` to produce `screen_ready`, ensuring no missing_processing_prerequisite errors.  

3. **Handle Failures**:  
   If prerequisites are unmet, the installation voids the image. Restart the workflow to address missing dependencies.  

## Verification  
- Confirm `screen_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `screen_ready` with missing prerequisites voids the image.  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation.  
- **No Redundant Installations**: Only install components explicitly required for `screen_ready`.  

## Output  
- `screen_ready` produced by `install_screen`.  
- A valid `available_outputs` list with no missing_processing_prerequisite errors.  

**Observations Preserved**  
- The trajectory failed at step 4 when installing `screen_ready`, citing `missing_processing_prerequisite`.  
- Available outputs before failure included `font_ready`, `glyph_ready`, and `runtime_ready`.  
- `runtime_ready` was present but insufficient for `screen_ready`.  

**Untested Possibilities**  
- Missing prerequisite could be `layout_ready`, `text_ready`, or `preview_ready`.  
- Hidden dependency chains (e.g., `layout_ready` requiring `text_ready`) may apply.
