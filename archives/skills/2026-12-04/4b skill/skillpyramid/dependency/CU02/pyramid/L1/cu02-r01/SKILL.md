---
name: dependency-cu02-cu02-r01
description: |
  **Provisional Skill: Export Installation Sequence**
---

# Provisional Skill: Export Installation Sequence  

## Purpose  
A concrete implementation of the structured dependency chain required to produce `export_ready` through sequential component installation.  

## When to Use  
When the required output `export_ready` depends on a fixed installation sequence of components with explicit prerequisite dependencies.  

## Inputs / Expected Context  
- Starting stock with pre-installed components (e.g., `runtime_ready`)  
- Required output `export_ready`  
- Available outputs from previous installations  

## Workflow  
[reuse skill: installation-sequence-with-dependency-constraints | when: export_ready | provides: structured installation sequence]  

## Verification  
- `export_ready` is present in available_outputs  
- All components in the sequence are installed in order  
- No component is installed without its prerequisite  

## Constraints / Guardrails  
- Components must be installed in the specified order  
- Cannot install a component already ready  
- Cannot install a component with missing prerequisites  
- Single-use installation prevents irreversible image voiding  

## Output  
A completed installation sequence with all required components installed in dependency order, producing `export_ready`.
