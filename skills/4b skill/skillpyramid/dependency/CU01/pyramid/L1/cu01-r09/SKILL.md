---
name: dependency-cu01-cu01-r09
description: |
  **Provisional Skill:** Achieves `pdf_ready` by delegating sequential component installation to a reusable pattern
---

# Provisional Skill: pdf_ready Implementation

## Purpose  
Achieve `pdf_ready` by delegating sequential component installation to a reusable pattern

## When to Use  
When `pdf_ready` requires installing components in the sequence: runtime → glyph → font → text → layout → pdf

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to `pdf_ready`  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: pdf_ready | provides: sequential installation of components]  
3. **Verify** all components in the sequence are installed in order.  
4. **Submit** when `pdf_ready` is confirmed in `available_outputs`.  

## Verification  
- `pdf_ready` is confirmed in `available_outputs`.  
- All components in the sequence (runtime, glyph, font, text, layout, pdf) are installed in order.  

## Constraints / Guardrails  
- Install only missing components in the specified sequence.  
- Missing prerequisites void the image.  
- Submit only when `pdf_ready` is confirmed.  

## Output  
`pdf_ready` achieved through sequential component installation, with all prerequisites installed in order.
