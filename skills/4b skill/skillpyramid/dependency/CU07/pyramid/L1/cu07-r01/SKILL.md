---
name: dependency-cu07-cu07-r01
description: |
  Installs components in sequence to achieve export_ready via shared installation pattern
---

# Provisional Skill: Sequential Component Installation for Export  

## Purpose  
Delegates sequential component installation to a shared pattern to achieve export_ready.  

## When to Use  
When a work order requires installing components in a predefined order to achieve export_ready.  

## Inputs / Expected Context  
- Starting_stock with pre-supplied components  
- Available_outputs list  
- Required_output: export_ready  

## Workflow  
[reuse skill: sequential-component-installation | when: export_ready | provides: component sequence]  
Install components in sequence as defined by the shared pattern to ensure all prerequisites for export_ready are met.  

## Verification  
Confirm that export_ready is achieved through the delegated installation sequence.  

## Constraints / Guardrails  
- Delegates to shared installation pattern  
- Installing components out of order voids the image  
- Submit only when all required outputs (including export_ready) are ready  

## Output  
Components installed in sequence to achieve export_ready
