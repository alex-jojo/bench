---
name: dependency-cu02-cu02-r17
description: |
  Screen Installation with Delegated Prerequisites
---

# Screen Installation with Delegated Prerequisites  

## Purpose  
Install `screen_ready` after delegating the foundational runtime → glyph → font → text → layout prerequisite sequence to a shared core installation skill  

## When to Use  
When the required output is `screen_ready` and the starting stock has no pre-installed components  

## Inputs / Expected Context  
- Starting stock with no pre-installed components (starting_stock empty)  
- No existing outputs for runtime, glyph, font, text, or layout in available_outputs  

## Workflow  
1. [reuse skill: core-installation-prerequisites | when: installing screen | provides: runtime, glyph, font, text, layout ready]  
2. Install `install_screen` → produces `screen_ready`  

## Verification  
Confirm `screen_ready` is present in `available_outputs` after execution  

## Constraints / Guardrails  
- The foundational prerequisite sequence (runtime → glyph → font → text → layout) must be completed via `core-installation-prerequisites` before installing `screen_ready`  
- Reinstalling already-ready components from the core sequence will void the image  
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied  

## Output  
`screen_ready` installed after completing the delegated foundational prerequisite sequence via `core-installation-prerequisites`
