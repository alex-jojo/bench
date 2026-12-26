---
name: dependency-cu02-cu02-r19
description: |
  Text Installation Dependency Chain (Revised)
---

# Text Installation Dependency Chain (Revised)  

## Purpose  
Delegate text installation prerequisites to the shared core dependency sequence for consistent component installation.  

## When to Use  
When installing the Text component requires the foundational runtime → glyph → font → text → layout sequence as a prerequisite.  

## Inputs / Expected Context  
- Starting stock with no pre-installed components (`starting_stock` empty)  
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout  

## Workflow  
1. [reuse skill: core-installation-prerequisites | when: installing text component | provides: runtime, glyph, font, text, layout readiness]  
2. Confirm `text_ready` is present in `available_outputs`  

## Verification  
Confirm `text_ready` is present in `available_outputs` after executing the core sequence.  

## Constraints / Guardrails  
- Reinstalling components via the core sequence after initial execution will void the image  
- The core sequence must be used in its entirety to avoid missing prerequisites  
- Independent installations (e.g., `install_font` and `install_layout`) may not be reordered or modified  

## Output  
`text_ready` installed as a result of the foundational dependency sequence executed via `core-installation-prerequisites`
