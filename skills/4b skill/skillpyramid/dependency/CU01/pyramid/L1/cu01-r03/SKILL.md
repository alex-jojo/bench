---
name: dependency-cu01-cu01-r03
description: |
  Achieve font_ready by delegating to a shared sequential installation process for component dependencies
---

# Provisional Skill

## Purpose  
Achieve font_ready by delegating to a shared sequential installation process for component dependencies.

## When to Use  
When font_ready requires installing runtime, glyph, and font in sequence, leveraging a shared installation workflow.

## Inputs / Expected Context  
- available_outputs containing pre-installed components  
- required_output set to font_ready  
- starting_stock with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: font_ready required | provides: runtime → glyph → font sequence]  
3. **Verify** the sequence completes successfully, confirming font_ready in available_outputs.  
4. **Submit** when all required outputs are ready.  

## Verification  
- The shared sequential installation process completes without voiding the image.  
- font_ready is confirmed in available_outputs.  

## Constraints / Guardrails  
- Delegates to sequential-component-installation for component installation sequences.  
- Missing prerequisites in the sequence void the image.  
- Submit only when all required outputs are ready.  

## Output  
font_ready confirmed via delegated sequential component installation.
