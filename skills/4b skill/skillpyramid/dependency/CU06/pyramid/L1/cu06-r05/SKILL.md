---
name: dependency-cu06-cu06-r05
description: |
  When to use dependency-cu06-cu06-r05.
---

# dependency-cu06-cu06-r05

## Purpose
Install `glyph_ready` directly when not already ready, while adhering to a shared prerequisite sequence for consistency with lower-level dependencies.

## When to Use
When `glyph_ready` is not yet installed and the prerequisite sequence (runtime, glyph, font, text, layout, pdf) must be validated before higher-level components.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).
- The `prerequisite-installation-sequence` skill must be executed first to validate the sequence.

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: validated sequence]
2. [reuse skill: install_glyph | when: after sequence | provides: glyph_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that `glyph_ready` is available after the sequence completes.
- Submit when `glyph_ready` is confirmed.

## Constraints / Guardrails
- Must follow the `prerequisite-installation-sequence` strictly; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the sequence it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated `glyph_ready` output after completing the prerequisite installation sequence.
