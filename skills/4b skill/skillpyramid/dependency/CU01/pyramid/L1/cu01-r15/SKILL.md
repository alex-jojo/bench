---
name: dependency-cu01-cu01-r15
description: |
  **Provisional Skill:**
---

To achieve `raster_ready`, delegate component installation to the sequential-component-installation skill, which handles predefined installation orders for required outputs.

# Provisional Skill: raster_ready

## Purpose  
Use the sequential-component-installation skill to install components in the correct order for achieving `raster_ready`.

## When to Use  
When `raster_ready` requires installing `runtime`, `glyph`, and `raster` in sequence.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to `raster_ready`  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. **Reuse** the sequential-component-installation skill:  
   [reuse skill: sequential-component-installation | when: required_output is raster_ready | provides: installation sequence for runtime, glyph, raster]  
3. **Verify** each installation step reduces work units and adds the corresponding `ready` state.  
4. **Submit** when all required outputs are ready.  

## Verification  
- `raster_ready` is confirmed in `available_outputs`.  
- Components `runtime`, `glyph`, and `raster` are installed in sequence.  

## Constraints / Guardrails  
- Only use the sequential-component-installation skill for this specific sequence.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
`raster_ready` is confirmed through sequential installation of `runtime`, `glyph`, and `raster`.
