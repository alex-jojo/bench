---
name: dependency-cu02-cu02-r07
description: |
  Layout Installation with Reused Prerequisites
---

# Layout Installation with Reused Prerequisites  

## Purpose  
Install the `Layout` component after ensuring foundational runtime → glyph → font → text → layout prerequisites are met via a shared dependency sequence  

## When to Use  
When installing `Layout` as part of a larger component workflow that requires the foundational sequence (runtime, glyph, font, text, layout) to be pre-installed  

## Inputs / Expected Context  
- Starting stock with no pre-installed components (starting_stock empty)  
- No existing outputs in available_outputs for runtime, glyph, font, text, or layout  

## Workflow  
1. [reuse skill: core-installation-prerequisites | when: installing layout | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready]  
2. Install `install_layout` → produces `layout_ready`  

## Verification  
Confirm `layout_ready` is present in `available_outputs` after execution, with all foundational outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) established via the reused core sequence  

## Constraints / Guardrails  
- The `core-installation-prerequisites` sequence must complete successfully before installing `Layout`  
- Reusing the core sequence ensures strict installation order compliance  
- Independent installations (e.g., `install_font` and `install_layout`) may be reordered only if dependencies are satisfied through the core sequence  

## Output  
`layout_ready` installed after successfully completing the foundational runtime → glyph → font → text → layout sequence via `core-installation-prerequisites`
