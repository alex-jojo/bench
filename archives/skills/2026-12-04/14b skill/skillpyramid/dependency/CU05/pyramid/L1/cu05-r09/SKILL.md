---
name: dependency-cu05-cu05-r09
description: |
  Component Installation Order for PDF Delivery (with base dependency reuse)
---

# Component Installation Order for PDF Delivery

## Purpose
Install the PDF component after verifying the foundational dependency chain (Runtime → Glyph → Font → Text) is complete, enabling successful delivery of `pdf_ready`.

## When to Use
When installing the PDF component as a higher-level output, ensuring the foundational dependency chain is already completed via the shared `runtime-glyph-font-text-chain` skill.

## Inputs / Expected Context
- The `runtime-glyph-font-text-chain` skill must already be completed (producing `text_ready`).
- No prior installation of `layout_ready` or `pdf_ready`.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies needed | provides: text_ready]
2. Install `install_layout` to produce `layout_ready`.
3. Install `install_pdf` to produce `pdf_ready`.
4. Submit once `pdf_ready` is confirmed.

## Verification
- Confirm `pdf_ready` is present in `available_outputs` without voiding the image.
- Ensure `text_ready` and `layout_ready` are prerequisites for `pdf_ready`.

## Constraints / Guardrails
- The `runtime-glyph-font-text-chain` must be fully completed before installing `layout` or `pdf`.
- Do not install `pdf` without confirming `layout_ready` is available.
- Work units decrease predictably with each installation attempt.

## Output
`pdf_ready`, confirming successful PDF component delivery after completing the foundational dependency chain.
