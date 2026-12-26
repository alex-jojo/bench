---
name: dependency-cu05-cu05-r01
description: |
  Provisional Skill: Export Dependency Chain with Reused Base
---

# Export Dependency Chain with Reused Base

## Purpose
Install the Export component by reusing the foundational Runtime-Glyph-Font-Text dependency chain and completing the sequence to `export_ready`.

## When to Use
When installing the Export component and its prerequisites, ensuring the foundational dependency chain is already completed.

## Inputs / Expected Context
- `text_ready` from the `runtime-glyph-font-text-chain` skill (already installed via reuse).
- No prior installation of `layout_ready`, `pdf_ready`, or `export_ready`.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies needed | provides: text_ready]
2. Install `install_layout` to produce `layout_ready`.
3. Install `install_pdf` to produce `pdf_ready`.
4. Install `install_export` to produce `export_ready`.
5. Submit once `export_ready` is confirmed.

## Verification
- Confirm `export_ready` is present in `available_outputs` without voiding the image.
- Ensure intermediate steps (`layout_ready`, `pdf_ready`) were installed correctly.

## Constraints / Guardrails
- Must install components in the sequence: `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`.
- Reuse `runtime-glyph-font-text-chain` to avoid redundant installations of `runtime_ready`, `glyph_ready`, `font_ready`, or `text_ready`.
- Do not proceed to `export_ready` without completing the full dependency chain.

## Output
`export_ready`, representing the completed Export component installation with all prerequisites satisfied.
