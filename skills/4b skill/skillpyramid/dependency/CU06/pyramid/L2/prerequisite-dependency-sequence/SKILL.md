---
name: prerequisite-dependency-sequence
description: |
  A high-level abstract skill defining the mandatory installation order of components to validate dependencies for higher-level tasks.
---

# Prerequisite Dependency Sequence

## Purpose
Ensure components are installed in a validated sequence to enable higher-level dependencies, following strict order and prerequisite rules.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., export_ready, pdf_ready, print_ready, raster_ready).

## Inputs / Expected Context
- Starting stock includes `runtime_ready` (as per common instructions).
- No direct inputs; relies on system state and installation tools.

## Workflow
1. Install components in the mandatory sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` to validate dependencies.
2. Use the sequence to enable higher-level components (e.g., `export_ready`, `print_ready`, `raster_ready`).
3. Submit when all required outputs are validated through the sequence.

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that higher-level components can be installed successfully after the sequence.

## Constraints / Guardrails
- Strict order: Skipping any step voids the image.
- Single-use installations: Reinstalling already ready components is invalid.
- Prerequisite checks: Higher-level components require validated sequence completion.

## Output
A validated dependency chain enabling the installation of higher-level components like `export_ready` and `pdf_ready`.
