---
name: dependency-cu01-cu01-r17
description: |
  **Provisional Skill:**
---

Installs components in sequence to achieve screen_ready, delegating to a standardized installation workflow.

# Dependency CU01-CU01-R17  

## Purpose  
Installs components in a sequential order to achieve screen_ready, leveraging a standardized installation workflow.

## When to Use  
When screen_ready requires components installed in the sequence: runtime → glyph → font → text → screen.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` of screen_ready  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: installing components in sequence | provides: install components in sequence]  
3. **Verify** each installation step reduces work units and adds the corresponding ready state.  
4. **Submit** when all required outputs are ready.  

## Verification  
- All components in the sequence are installed in order.  
- `screen_ready` is confirmed in `available_outputs`.  

## Constraints / Guardrails  
- Delegates to standardized installation workflow for sequence enforcement.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence, with `screen_ready` confirmed.
