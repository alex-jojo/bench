---
name: dependency-cu09-cu09-r11
description: |
  **Provisional Skill:**
---

To achieve the required output `preview_ready`, delegate component installation to a standardized sequence workflow that ensures dependency resolution.  

# Provisional Skill: Preview Component Installation  

## Purpose  
Execute a standardized component installation sequence to satisfy dependencies for the `preview_ready` output.  

## When to Use  
When the `preview_ready` output requires installing `runtime`, `glyph`, `font`, `text`, and `screen` in sequence before `preview_ready` can be achieved.  

## Inputs / Expected Context  
- Target output: `preview_ready`  
- Component sequence: `runtime`, `glyph`, `font`, `text`, `screen`  
- Available outputs from the current image  

## Workflow  
[reuse skill: sequential-component-installation | when: preview_ready | provides: component sequence]  
1. The `sequential-component-installation` skill handles installing `runtime`, `glyph`, `font`, `text`, and `screen` in order.  
2. Verify all components are installed and ready.  
3. Install `preview` after the sequence completes.  
4. Submit when `preview_ready` is confirmed.  

## Verification  
- All components in the sequence (`runtime`, `glyph`, `font`, `text`, `screen`) are installed in order.  
- `preview_ready` is present in available_outputs.  
- No missing components in the sequence.  

## Constraints / Guardrails  
- Missing any component in the sequence voids the image.  
- Components must be installed in the exact order specified.  
- Install only missing components needed for `preview_ready`.  
- Submit only when all required outputs are ready.  

## Output  
A successfully installed sequence of components that meets the dependencies for `preview_ready`.
