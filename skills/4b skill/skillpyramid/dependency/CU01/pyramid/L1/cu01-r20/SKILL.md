---
name: dependency-cu01-cu01-r20
description: |
  Install text_ready by delegating to sequential-component-installation for component dependencies
---

# Dependency Component Installation

## Purpose  
Delegate sequential component installation to a shared atomic skill to achieve text_ready while avoiding non-required installations.

## When to Use  
When text_ready requires installing glyph_ready, font_ready, and text_ready in sequence, and no other components are needed for the required_output.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` set to text_ready  
- `starting_stock` with initial component states  

## Workflow  
1. [reuse skill: sequential-component-installation | when: required_output is text_ready | provides: installation sequence up to text_ready]  
2. Verify text_ready is confirmed in `available_outputs`.  
3. Submit when all required outputs (text_ready) are ready.  

## Verification  
- text_ready is confirmed in `available_outputs`.  
- No non-required components (e.g., pdf_ready) were installed.  

## Constraints / Guardrails  
- Sequential-component-installation is used only when required_output is text_ready.  
- Avoid installing components outside the sequence (e.g., pdf_ready).  
- Submit only when text_ready is confirmed.  

## Output  
text_ready installed via delegated sequential installation, with no invalid component additions.
