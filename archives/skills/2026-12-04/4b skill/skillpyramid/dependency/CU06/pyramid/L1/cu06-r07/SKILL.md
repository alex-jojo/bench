---
name: dependency-cu06-cu06-r07
description: |
  **Provisional Skill:**
---

Delegates to the shared prerequisite-installation-sequence skill to validate the installation order required for layout_ready. This skill confirms the sequence of installations (runtime, glyph, font, text, layout, pdf) ensures layout_ready is achieved through standardized, reusable operations.

# Provisional Skill

## Purpose
A reusable atomic skill that delegates to the shared prerequisite-installation-sequence to validate the installation order required for layout_ready.

## When to Use
When confirming the installation sequence (runtime, glyph, font, text, layout, pdf) is correctly executed to achieve layout_ready.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).

## Workflow
[reuse skill: prerequisite-installation-sequence | when: required installation sequence | provides: layout_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that layout_ready is achieved through the shared sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (layout_ready, etc.).

## Output
A validated sequence of installations enabling the installation of dependent components like layout_ready.
