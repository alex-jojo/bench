---
name: dependency-cu05-cu05-r04
description: |
  Dependency Resolution for PDF Installation (with shared chain reuse)
---

# Dependency Resolution for PDF Installation

## Purpose
Install the PDF component after ensuring the foundational runtime-glyph-font-text dependency chain is complete.

## When to Use
When resolving dependencies for PDF installation after the foundational runtime-glyph-font-text chain is confirmed as complete.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of glyph, font, or text components.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: foundational dependencies needed | provides: text_ready]
2. Install `install_pdf` to produce `pdf_ready`.
3. Submit once `pdf_ready` is confirmed.

## Verification
- Confirm `text_ready` is present in `available_outputs` via the reused chain.
- Attempt `install_pdf` and verify `pdf_ready` is achieved without image voiding.

## Constraints / Guardrails
- Must ensure the reused chain completes successfully before attempting `install_pdf`.
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations.
- Do not proceed to higher-level components (e.g., Layout, PDF) until this chain is fully completed.
- Note: Even with `text_ready`, `install_pdf` may fail due to missing prerequisites like `layout_ready` or `raster_ready`.

## Output
`pdf_ready`, contingent on resolving additional prerequisites beyond the foundational chain.
