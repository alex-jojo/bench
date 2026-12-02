---
name: dependency-cu07-cu07-r04
description: |
  Installs font_ready after reusing the runtime-glyph installation sequence with text readiness
---

# Font Installation Dependency Chain

## Purpose
Installs the font_ready component after reusing the critical runtime-glyph installation sequence and ensuring text readiness.

## When to Use
- When `font_ready` is required with starting stock containing `runtime_ready`
- After successful completion of the runtime-glyph installation sequence

## Inputs / Expected Context
- `starting_stock` must contain `runtime_ready` or be empty
- No other components are required for this atomic sequence

## Workflow
1. [reuse skill: runtime-glyph-installation | when: installing runtime and glyph | provides: runtime_ready and glyph_ready]
2. Install `text_ready` using `install_text` after confirming `glyph_ready` is available
3. Install `font_ready` using `install_font` after confirming `text_ready` is available
4. (Optional) Install `pdf_ready` using `install_pdf` if additional prerequisites are met

## Verification
- Confirm `runtime_ready` and `glyph_ready` are present in `available_outputs` (via reused skill)
- Ensure `text_ready` and `font_ready` are installed successfully
- Validate no irreversible failures occurred during installation

## Constraints / Guardrails
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies
- Installing `glyph_ready` without `runtime_ready` voids the image
- Do not reorder steps; `runtime` must precede `glyph`, which must precede `text`, which must precede `font`
- The `runtime-glyph-installation` reuse ensures atomicity of the shared sequence
