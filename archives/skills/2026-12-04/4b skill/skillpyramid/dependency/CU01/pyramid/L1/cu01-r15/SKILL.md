---
name: dependency-cu01-cu01-r15
description: |
  Delegates the installation of prerequisite components (runtime, glyph, raster) to the shared installation-sequence-core skill to achieve raster_ready.
---

# Component Installation Sequence for Raster Ready  

## Purpose  
Delegate the installation of prerequisite components to the shared installation-sequence-core skill for standardized installation sequences when achieving raster_ready.  

## When to Use  
When achieving raster_ready through a standardized installation sequence managed by installation-sequence-core.  

## Inputs / Expected Context  
- Available outputs from starting_stock  
- Work units available for installation  
- Required output raster_ready  

## Workflow  
[reuse skill: installation-sequence-core | when: required output is raster_ready | provides: installation sequence for prerequisite components]  

## Verification  
- `raster_ready` must be present in available_outputs  
- No missing prerequisites during installation  
- Submit only when all requested outputs are ready  

## Constraints / Guardrails  
- Components must be installed in the specified sequence  
- Installing a component already ready or with missing prerequisites voids the image  
- Submit only when all requested outputs are ready  
- Single-use installation: reinstalling a component voids the image  

## Output  
Installation sequence provided by installation-sequence-core that enables raster_ready through prerequisite component installation
