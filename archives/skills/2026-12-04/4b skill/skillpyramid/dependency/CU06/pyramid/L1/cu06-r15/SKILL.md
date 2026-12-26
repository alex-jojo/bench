---
name: dependency-cu06-cu06-r15
description: |
  **Provisional Skill:**
---

To achieve `raster_ready`, first validate the prerequisite installation sequence via [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence_ready], then install `raster`.

# Provisional Skill

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components like `raster_ready`.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., `raster_ready`).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence_ready]
2. [reuse skill: install_raster | when: after sequence | provides: raster_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence via the shared skill.
- Validate that `raster_ready` can be installed successfully after the sequence is validated.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (e.g., `raster_ready`).

## Output
A validated sequence of installations enabling the installation of dependent components like `raster_ready`.
