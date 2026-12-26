---
name: dependency-cu01-cu01-r01
description: |
  **Provisional Skill:** Delegates prerequisite component installation sequence to core reusable pattern to achieve `export_ready`.
---

# Provisional Skill: Export Ready  

## Purpose  
Delegate prerequisite component installation sequence to core reusable pattern to achieve `export_ready`.  

## When to Use  
When installing components in sequence to enable `export_ready` through dependency chains.  

## Inputs / Expected Context  
- Available outputs from starting_stock  
- Work units available for installation  
- Required output to achieve (`export_ready`)  

## Workflow  
[reuse skill: installation-sequence-core | when: export_ready | provides: runtime → glyph → font → text → layout → pdf]  
Submit installation when all required outputs are ready.  

## Verification  
- Required output (`export_ready`) must be present in available_outputs  
- All components in the sequence must be installed in order  
- No missing prerequisites during installation  

## Constraints / Guardrails  
- Components must be installed in the specified sequence  
- Installing a component already ready or with missing prerequisites voids the image  
- Submit only when all requested outputs are ready  
- Single-use installation: reinstalling a component voids the image  

## Output  
Installation sequence that enables `export_ready` through prerequisite component installation
