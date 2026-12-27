---
name: sequential-component-installation
description: |
  Install components in a predefined order to achieve required outputs using a shared atomic capability
---

# Sequential Component Installation  

## Purpose  
Install components in a specific sequence to achieve required outputs while adhering to single-use installation rules.  

## When to Use  
When a required output depends on a chain of prerequisite components installed in a specific order.  

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` to achieve  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: required_output | provides: component installation sequence]  
3. **Verify** each installation step reduces work units and adds the corresponding `ready` state.  
4. **Submit** when all required outputs are ready.  

## Verification  
- All components in the sequence are installed in order.  
- `required_output` is confirmed in `available_outputs`.  

## Constraints / Guardrails  
- Install only missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence, with `required_output` confirmed.
