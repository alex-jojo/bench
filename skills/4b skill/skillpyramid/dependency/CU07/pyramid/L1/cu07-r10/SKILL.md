---
name: dependency-cu07-cu07-r10
description: |
  **Provisional Skill:** Installs components in sequence to achieve pdf_ready, leveraging shared installation pattern
---

# Provisional Skill: PDF Installation  

## Purpose  
A reusable pattern for installing components in sequence to achieve pdf_ready, using a shared installation workflow.  

## When to Use  
When a work order requires installing components in sequence to achieve pdf_ready, with dependencies on layout_ready and other prerequisites.  

## Inputs / Expected Context  
- Starting_stock with pre-supplied components  
- Available_outputs list  
- Required_output: pdf_ready  

## Workflow  
[reuse skill: sequential-component-installation | when: pdf_ready | provides: sequential installation of runtime → glyph → font → text → layout → raster → pdf]  

## Verification  
Check that pdf_ready is installed and all prerequisite components (runtime, glyph, font, text, layout, raster) are installed in sequence.  

## Constraints / Guardrails  
- Must follow exact installation sequence  
- Installing a component before its prerequisite voids the image  
- Submit only when all required outputs (pdf_ready) are ready  

## Output  
Components installed in sequence to achieve pdf_ready, with validation of prerequisite installations.
