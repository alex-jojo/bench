---
name: dependency-cu07-cu07-r05
description: |
  **Provisional Skill:** Uses a shared sequential installation pattern to achieve required outputs by delegating to a standardized component installation sequence.
---

# Provisional Skill  

## Purpose  
Leverages a shared sequential installation pattern to achieve required outputs by delegating to a standardized component installation sequence.  

## When to Use  
When a work order requires installing components in a predefined order to achieve a required output, particularly when the sequence involves runtime → glyph → font → text → layout → raster → pdf.  

## Inputs / Expected Context  
- Starting_stock with pre-supplied components  
- Available_outputs list  
- Required_output to achieve  
- [reuse skill: sequential-component-installation | when: required_output | provides: sequential installation of prerequisite components]  

## Workflow  
1. [reuse skill: sequential-component-installation | when: required_output | provides: sequential installation of prerequisite components]  
2. Submit_installation after all components are ready  

## Verification  
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved.  

## Constraints / Guardrails  
- Must install components in exact sequence  
- Installing a component before its prerequisite voids the image  
- Submit only when all required outputs are ready  

## Output  
Components installed in sequence to achieve required_output
