---
name: dependency-cu01-cu01-r13
description: |
  **Provisional Skill:** Delegates sequential component installation to a reusable pattern to achieve `print_ready`
---

# Provisional Skill  

## Purpose  
Delegates sequential component installation to a reusable pattern to achieve `print_ready` while adhering to installation constraints.  

## When to Use  
When `print_ready` requires installing `runtime`, `glyph`, `raster`, and `print` in sequence, followed by submission.  

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to `print_ready`  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: required_output is print_ready | provides: sequential installation of runtime → glyph → raster → print]  
3. **Submit** when all required outputs (`print_ready`) are ready.  

## Verification  
- `print_ready` is confirmed in `available_outputs`.  
- Installation sequence reduces work units and adds `ready` states for each component.  

## Constraints / Guardrails  
- Delegates to `sequential-component-installation` for component installation.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
`print_ready` confirmed through sequential component installation.
