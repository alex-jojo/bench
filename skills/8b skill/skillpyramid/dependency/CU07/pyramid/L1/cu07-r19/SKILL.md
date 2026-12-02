---
name: dependency-cu07-cu07-r19
description: |
  Installs text_ready after runtime, glyph, and font components via delegated operations
---

# Text Installation Sequence

## Purpose  
Installs the `text_ready` component after ensuring all prerequisite components (`runtime`, `glyph`, and `font`) are installed through delegated operations.

## When to Use  
Use this sequence when installing `text_ready` requires prior installation of `runtime`, `glyph`, and `font` components, as observed in tasks involving text dependencies.

## Inputs / Expected Context  
- `runtime_ready` must be present in `starting_stock` or previously installed.  
- No other components are required for this atomic sequence.  

## Workflow  
1. [reuse skill: runtime-glyph-installation | when: installing runtime and glyph | provides: runtime_ready and glyph_ready]  
2. Install `font_ready` using `install_font`.  
3. Install `text_ready` using `install_text` after confirming `font_ready` is available.  

## Verification  
- Confirm `runtime_ready`, `glyph_ready`, and `font_ready` are all present in `available_outputs`.  
- Ensure `text_ready` is explicitly produced before submission.  
- Validate no irreversible failures occurred during installation.  

## Constraints / Guardrails  
- This sequence is critical for tasks requiring `text_ready` dependencies.  
- Installing `text_ready` without prior `runtime`, `glyph`, or `font` voids the image.  
- Do not reorder steps; prerequisites must be installed in sequence.  

## Output  
Provides `text_ready` for use in higher-level tasks or submission.
