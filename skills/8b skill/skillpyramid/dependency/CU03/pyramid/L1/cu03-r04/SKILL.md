---
name: dependency-cu03-cu03-r04
description: |
  Installs font component with prerequisite validation using shared installation pattern
---

# Font Installation Dependency

## Purpose  
Installs the `font_ready` component while validating prerequisites through a shared validation mechanism, ensuring no irreversible failures due to missing dependencies.

## When to Use  
Use this skill when installing the `font_ready` component after confirming `runtime_ready` is present. It applies to workflows requiring prerequisite validation for font installation.

## Inputs / Expected Context  
- `available_outputs`: Must include `runtime_ready` to proceed with font installation.  
- `install_tool`: The `install_font` tool for the target component.  
- `required_output`: The `font_ready` output produced by the installation.  

## Workflow  
1. [reuse skill: component-installation-prerequisite-validation | when: installing font component | provides: prerequisite-checked installation]  
2. Confirm `font_ready` is in `available_outputs` after successful installation  
3. Parallel installations of `glyph_ready` and `text_ready` may proceed independently  

## Verification  
- Confirm `font_ready` is in `available_outputs`  
- Ensure no prerequisite violations occurred during installation  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures.  

## Output  
- The `font_ready` component produced by the installed font supplier  
- A valid `available_outputs` list with no missing_processing_prerequisite errors
