---
name: dependency-cu09-cu09-r03
description: |
  **Provisional Skill:** Delegates sequential component installation to a standardized workflow for achieving font_ready.
---

# Provisional Skill  

## Purpose  
Delegate standardized sequential component installation to ensure prerequisites are met for font_ready.  

## When to Use  
When installing components in the order **Runtime → Glyph → Font** to achieve **font_ready**.  

## Inputs / Expected Context  
- Target output: **font_ready**  
- Component sequence: **Runtime → Glyph → Font**  
- Available outputs from the current image  

## Workflow  
[reuse skill: sequential-component-installation | when: installing components in order for font_ready | provides: standardized sequence to meet dependencies]  

## Verification  
- **font_ready** must be present in available_outputs  
- All components in the sequence must be installed in the specified order  
- No missing prerequisites in the sequence  

## Constraints / Guardrails  
- Missing any component in the sequence voids the image  
- Components must be installed in the exact order: Runtime → Glyph → Font  
- Submit only when **font_ready** is confirmed  

## Output  
A successfully installed sequence of components that meets the requirements for **font_ready**.
