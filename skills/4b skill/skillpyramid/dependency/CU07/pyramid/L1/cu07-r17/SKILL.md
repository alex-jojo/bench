---
name: screen-installation-sequence
description: |
  A reusable pattern for installing components in a specific sequence to achieve screen_ready.
---

# Screen Installation Sequence  

## Purpose  
A reusable pattern for installing components in a specific sequence to achieve screen_ready.  

## When to Use  
When a work order requires installing components in a predefined order to achieve screen_ready.  

## Inputs / Expected Context  
- Starting_stock with pre-supplied components  
- Available_outputs list  
- Required_output to achieve (screen_ready)  

## Workflow  
1. [reuse skill: sequential-component-installation | when: required_output is screen_ready | provides: sequential installation of components in order]  
2. Submit_installation after all components are ready  

## Verification  
Check that all components (runtime, glyph, font, text, layout, screen) are installed in order and screen_ready is achieved.  

## Constraints / Guardrails  
- Must install components in exact sequence  
- Installing a component before its prerequisite voids the image  
- Submit only when all required outputs are ready  

## Output  
Components installed in sequence to achieve screen_ready
