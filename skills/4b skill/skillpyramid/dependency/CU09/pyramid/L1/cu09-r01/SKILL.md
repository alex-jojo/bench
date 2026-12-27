---
name: dependency-cu09-cu09-r01
description: |
  **Provisional Skill:**
---

To achieve the required output `export_ready`, delegate the sequential component installation process to the standardized `sequential-component-installation` skill.  

# Provisional Skill  

## Purpose  
Delegate the installation of components in a specific dependency chain to achieve the `export_ready` output.  

## When to Use  
When the `export_ready` output requires installing components in the order: `runtime`, `glyph`, `font`, `layout`, `pdf`, followed by `export`.  

## Inputs / Expected Context  
- Target output: `export_ready`  
- Component sequence: `runtime`, `glyph`, `font`, `layout`, `pdf`, `export`  
- Available outputs from the current image  

## Workflow  
[reuse skill: sequential-component-installation | when: export_ready | provides: runtime → glyph → font → layout → pdf → export]  
Confirm the final component (`export`) is ready. Submit the work order when all required outputs are achieved.  

## Verification  
- All components in the sequence must be installed in the specified order.  
- The final component (`export`) must be ready.  
- The `export_ready` output must be present in available_outputs.  

## Constraints / Guardrails  
- Missing any component in the sequence voids the image.  
- Components must be installed in the exact order specified.  
- Install only missing components needed for the required output.  
- Submit only when all required outputs are ready.  

## Output  
A successfully installed sequence of components that meets the required output dependencies for `export_ready`.
