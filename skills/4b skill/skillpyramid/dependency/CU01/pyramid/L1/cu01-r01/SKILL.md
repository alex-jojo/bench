---
name: dependency-cu01-cu01-r01
description: |
  Delegates to sequential-component-installation to achieve export_ready through required component sequence
---

# Export Ready via Sequential Installation  

## Purpose  
Delegate to a standardized installation sequence to achieve export_ready while preserving task-specific workflow.  

## When to Use  
When the required output is export_ready and the sequence of components (runtime → glyph → font → text → layout → pdf → export) must be installed in order.  

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to export_ready  
- `starting_stock` with initial component states  

## Workflow  
1. [reuse skill: sequential-component-installation | when: required_output is export_ready | provides: sequential installation of components to achieve export_ready]  
2. Submit when all required outputs are ready.  

## Verification  
- `export_ready` is confirmed in `available_outputs`.  
- All components in the sequence are installed in order.  

## Constraints / Guardrails  
- Only install missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence, with `export_ready` confirmed.
