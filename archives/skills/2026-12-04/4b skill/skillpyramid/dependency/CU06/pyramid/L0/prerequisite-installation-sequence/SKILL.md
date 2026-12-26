---
name: prerequisite-installation-sequence
description: |
  A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components.
---

# Prerequisite Installation Sequence

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components like export_ready and pdf_ready.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., export_ready, pdf_ready, print_ready, raster_ready).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).

## Workflow
1. [reuse skill: install_runtime | when: initial setup | provides: runtime_ready]
2. [reuse skill: install_glyph | when: after runtime_ready | provides: glyph_ready]
3. [reuse skill: install_font | when: after glyph_ready | provides: font_ready]
4. [reuse skill: install_text | when: after font_ready | provides: text_ready]
5. [reuse skill: install_layout | when: after text_ready | provides: layout_ready]
6. [reuse skill: install_pdf | when: after layout_ready | provides: pdf_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that higher-level components (e.g., export_ready) can be installed successfully after this sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated sequence of installations enabling the installation of dependent components like export_ready and pdf_ready.
