---
name: dependency-cu07-cu07-r02
description: |
  Delegates sequential component installation to a reusable pattern for achieving required outputs
---

# Provisional Skill: Dependency-CU07-CU07-R02  

## Purpose  
A reusable pattern for installing components in a predefined sequence to achieve required outputs, with validation of prerequisite dependencies.  

## When to Use  
When a work order requires installing components in a specific order to achieve a required output, particularly for `export_ready`.  

## Inputs / Expected Context  
- Starting_stock with pre-supplied components  
- Available_outputs list  
- Required_output to achieve (e.g., `export_ready`)  

## Workflow  
1. [reuse skill: sequential-component-installation | when: required_output is export_ready | provides: sequential installation of components]  
2. Submit_installation after all components are ready  

## Verification  
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved.  

## Constraints / Guardrails  
- Must install components in exact sequence  
- Installing a component before its prerequisite voids the image  
- Submit only when all required outputs are ready  

## Output  
Components installed in sequence to achieve required_output
