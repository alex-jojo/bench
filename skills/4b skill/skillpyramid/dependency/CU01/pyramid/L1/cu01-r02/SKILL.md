---
name: dependency-cu01-cu01-r02
description: |
  Address installation failures by leveraging a shared sequential installation workflow for component dependencies.
---

# dependency-cu01-cu01-r02

## Purpose  
Address installation failures by leveraging a shared sequential installation workflow for component dependencies.

## When to Use  
When `export_ready` installation fails due to missing prerequisites like `layout_ready`, and the required sequence of installations is needed.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` to achieve (`export_ready`)  
- `starting_stock` with initial component states  

## Workflow  
[reuse skill: sequential-component-installation | when: required outputs depend on a chain of prerequisites | provides: sequential installation of components]  
1. Verify that `layout_ready` is installed as a prerequisite for `export_ready`.  
2. Submit when all required outputs are confirmed in `available_outputs`.  

## Verification  
- `layout_ready` is present in `available_outputs` before attempting `install_export`.  
- `export_ready` is confirmed in `available_outputs` after successful installation.  

## Constraints / Guardrails  
- Use the shared skill to handle installation sequences.  
- Ensure `layout_ready` is installed before `export_ready`.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence with `export_ready` confirmed, adhering to prerequisite dependencies.
