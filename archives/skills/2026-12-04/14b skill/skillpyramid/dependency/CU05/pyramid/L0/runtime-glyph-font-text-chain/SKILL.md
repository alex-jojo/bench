---
name: runtime-glyph-font-text-chain
description: |
  Installs the foundational dependency chain of Runtime → Glyph → Font → Text required for higher-level components.
---

# Runtime-Glyph-Font-Text Dependency Chain

## Purpose
Provide the base dependencies needed for components like Layout, PDF, Raster, Screen, and Print by installing the core sequence of runtime, glyph, font, and text.

## When to Use
When setting up the base dependencies before installing higher-level components that require these prerequisites (e.g., Layout, PDF, Raster, Screen).

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of glyph, font, or text components.

## Workflow
[reuse skill: runtime-glyph-font-text-chain | when: dependency chain setup | provides: runtime-glyph-font-text-chain]
1. Install `install_runtime` to produce `runtime_ready`.
2. Install `install_glyph` to produce `glyph_ready`.
3. Install `install_font` to produce `font_ready`.
4. Install `install_text` to produce `text_ready`.
5. Submit once `text_ready` is confirmed.

## Verification
- Confirm `text_ready` is present in `available_outputs` without voiding the image.
- Ensure no intermediate steps failed due to missing prerequisites.

## Constraints / Guardrails
- Must install components in the exact sequence: runtime → glyph → font → text. Skipping any step risks irreversible failure.
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations.
- Do not proceed to higher-level components (e.g., Layout, PDF) until this chain is fully completed.

## Output
`text_ready`, serving as the foundational prerequisite for advanced components like Layout, PDF, Raster, Screen, and Print.
