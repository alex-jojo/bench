---
name: dependency-cu10-cu10-r11
description: |
  Sequential Component Installation for Preview Readiness
---

# Sequential Component Installation for Preview Readiness

## Purpose
Installs components in a sequential order to achieve preview_ready output, reusing shared operations where applicable.

## When to Use
Use this skill when installing components that require a specific dependency chain leading to preview_ready, including runtime_ready as a prerequisite.

## Inputs / Expected Context
- No specific inputs required beyond the initial image state.
- Assumes no pre-installed components in starting_stock.

## Workflow
1. [reuse skill: install-runtime | when: runtime_required | provides: runtime_ready]  
2. Call `install_glyph` to install the locked Glyph component.  
3. Call `install_font` to install the locked Font component.  
4. Call `install_layout` to install the locked Layout component.  
5. Call `install_screen` to install the locked Screen component.  
6. Call `install_preview` to install the locked Preview component.  
7. Confirm `preview_ready` is in `available_outputs` and all prior steps have succeeded.  
8. Call `submit_installation` to finalize the workflow.  

## Verification
- Check that `runtime_ready` appears in `available_outputs` after step 1.  
- Confirm `preview_ready` is present in `available_outputs` before submission.  

## Constraints / Guardrails
- Single-use: Installing any component with missing prerequisites voids the image.  
- Work units are consumed for each installation step except the reuse of `install-runtime`.  
- Must ensure `runtime_ready` is available before proceeding to `glyph_ready`.
