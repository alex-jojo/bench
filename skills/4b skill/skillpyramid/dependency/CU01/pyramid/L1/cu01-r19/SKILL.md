---
name: dependency-cu01-cu01-r19
description: |
  Achieves text_ready via shared installation sequence
---

## Purpose  
Delegate component installation sequence to a shared skill to achieve text_ready while preserving workflow constraints.  

## When to Use  
When installing components required for text_ready, leveraging a standardized installation sequence for prerequisite components.  

## Inputs / Expected Context  
- Starting_stock outputs  
- Work units available for installation  
- Required output: text_ready  

## Workflow  
[reuse skill: installation-sequence-core | when: installing components for text_ready | provides: installation sequence of runtime, glyph, font, text]  
- Submit installation when text_ready is confirmed in available_outputs  

## Verification  
- text_ready must appear in available_outputs  
- No missing prerequisites during installation  
- Submission occurs only when all required outputs are ready  

## Constraints / Guardrails  
- Components must be installed in the specified sequence  
- Installing a component already ready or with missing prerequisites voids the image  
- Submit only when text_ready is finalized  
- Single-use installation: reinstalling a component voids the image  

## Output  
text_ready achieved through standardized prerequisite component installation sequence
