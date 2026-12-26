---
name: dependency-cu06-cu06-r20
description: |
  When to use dependency-cu06-cu06-r20.
---

# dependency-cu06-cu06-r20

## Purpose
A skill that leverages the prerequisite installation sequence to validate dependencies before installing higher-level components.

## When to Use
When ensuring that components like `export_ready`, `pdf_ready`, `print_ready`, and `raster_ready` are installed only after their required prerequisite sequence (runtime, glyph, font, text, layout, pdf).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]
2. [reuse skill: install_export | when: after pdf_ready | provides: export_ready]
3. [reuse skill: install_print | when: after pdf_ready | provides: print_ready]
4. [reuse skill: install_raster | when: after pdf_ready | provides: raster_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence via the shared skill.
- Validate that higher-level components (e.g., export_ready, print_ready, raster_ready) can be installed successfully after the sequence.

## Constraints / Guardrails
- Must rely on the shared sequence skill for prerequisite validation.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot bypass the sequence for higher-level components without violating rules.

## Output
A validated dependency chain enabling the installation of higher-level components like `export_ready` and `pdf_ready`.
