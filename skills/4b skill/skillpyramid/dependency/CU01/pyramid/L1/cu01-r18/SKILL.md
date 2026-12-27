---
name: dependency-cu01-cu01-r18
description: |
  Install screen_ready only after confirming all prerequisites via a predefined component installation sequence
---

# Provisional Skill: Screen Installation

## Purpose  
Install screen_ready only after confirming all prerequisites via a predefined component installation sequence.

## When to Use  
When installing screen_ready requires dependencies beyond runtime_ready, as evidenced by failed installation attempts without proper prerequisites.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` of screen_ready  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: install runtime → glyph → font → text → layout → pdf → export | provides: sequential installation sequence]  
3. **Inspect** again to confirm all prerequisites are installed.  
4. **Install** screen_ready only if prerequisites are met.  
5. **Submit** when screen_ready is confirmed in available_outputs.  

## Verification  
- All components in the sequence are installed in order.  
- screen_ready is confirmed in available_outputs.  

## Constraints / Guardrails  
- Install only missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when screen_ready is ready.  

## Output  
screen_ready installed after confirming all prerequisites via sequential installation.
