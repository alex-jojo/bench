---
name: dependency-cu01-cu01-r07
description: |
  **Provisional Skill:** Delegates sequential component installation to a shared capability to achieve `layout_ready` while adhering to single-use installation rules.
---

# Provisional Skill  

## Purpose  
Delegate sequential component installation to a shared capability to achieve `layout_ready` while adhering to single-use installation rules.  

## When to Use  
When `layout_ready` requires installing prerequisite components (e.g., `runtime`, `glyph`, `font`, `text`) in a specific order.  

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` to achieve (`layout_ready`)  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: installing components in sequence | provides: runtime → glyph → font → text → layout → pdf → export]  
3. **Verify** all components in the sequence are installed in order.  
4. **Submit** when `layout_ready` is confirmed in `available_outputs`.  

## Verification  
- All components in the sequence are installed in order.  
- `layout_ready` is confirmed in `available_outputs`.  

## Constraints / Guardrails  
- Install only missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence, with `layout_ready` confirmed.
