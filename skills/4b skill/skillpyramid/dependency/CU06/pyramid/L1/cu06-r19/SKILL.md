---
name: dependency-cu06-cu06-r19
description: |
  **Provisional Skill:**
---

The required output `text_ready` is achieved by delegating to the shared prerequisite installation sequence, ensuring components (runtime, glyph, font, text) are installed in validated order.  

# Provisional Skill  

## Purpose  
Delegate the installation of `text_ready` to a shared sequence of prerequisite installations.  

## When to Use  
When `text_ready` requires components `runtime`, `glyph`, `font`, and `text` to be installed in sequence.  

## Inputs / Expected Context  
- No direct inputs; relies on system state and installation tools.  
- Starting stock includes `runtime_ready` (as per common instructions).  

## Workflow  
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]  
2. Submit installation when `text_ready` is confirmed.  

## Verification  
- Confirm `text_ready` is produced after the shared sequence completes.  
- Validate that no intermediate steps are skipped or reordered.  

## Constraints / Guardrails  
- Must follow the shared sequence strictly; skipping steps voids the image.  
- Cannot reinstall already ready components.  
- Dependencies on the shared sequence are mandatory.  

## Output  
A validated `text_ready` output via the shared prerequisite installation sequence.
