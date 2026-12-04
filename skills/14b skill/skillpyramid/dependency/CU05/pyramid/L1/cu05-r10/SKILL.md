---
name: dependency-cu05-cu05-r10
description: |
  PDF Installation Prerequisites with Reused Dependency Chain
---

# PDF Installation Prerequisites with Reused Dependency Chain

## Purpose
Verify and address missing prerequisites for PDF installation after reusing the foundational Runtime-Glyph-Font-Text dependency chain.

## When to Use
When attempting to install `pdf_ready` after confirming the foundational dependency chain is complete but encountering missing prerequisites beyond `text_ready`.

## Inputs / Expected Context
- `text_ready` already installed via `runtime-glyph-font-text-chain` (or confirmed in `starting_stock`)
- Failed `install_pdf` attempt with `missing_processing_prerequisite` error
- Remaining work units (e.g., 8 units available in observed case)

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: installing pdf prerequisites | provides: text_ready]
2. Attempt `install_pdf` again after confirming `text_ready` is available
3. If failure persists, inspect `episode_completed_operations` to identify unmet dependencies (e.g., `layout_ready`, `raster_ready`)

## Verification
- Confirm `text_ready` is present without voiding the image
- Check if `install_pdf` now succeeds or identifies new missing prerequisites
- Use `inspect` to analyze `episode_completed_operations` for implicit dependencies

## Constraints / Guardrails
- Do not skip the foundational chain installation via `runtime-glyph-font-text-chain`
- Avoid redundant `install_runtime`/`install_glyph`/`install_font`/`install_text` calls
- Prioritize inspecting `episode_completed_operations` over speculative installations

## Output
Either:
- `pdf_ready` if prerequisites are now satisfied
- Diagnostic insight into additional missing dependencies (e.g., `layout_ready`, `raster_ready`)
