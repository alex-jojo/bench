---
name: dependency-cu06-cu06-r13
description: |
  **Provisional Skill:**
---

To achieve the required output `print_ready`, first execute the prerequisite-installation-sequence, then install `raster_ready` and `print_ready` in sequence. This workflow ensures all dependencies are validated before final submission.

# Provisional Skill

## Purpose
A concrete workflow for achieving `print_ready` by leveraging a shared installation sequence and adding final components.

## When to Use
When installing `print_ready` after validating the prerequisite installation sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence of runtime, glyph, font, text, layout, pdf]
2. [reuse skill: install_raster | when: after pdf | provides: raster_ready]
3. [reuse skill: install_print | when: after raster | provides: print_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence via the shared skill.
- Validate that `raster_ready` and `print_ready` are installed successfully after the sequence.
- Submit when all requested outputs are ready (step 3).

## Constraints / Guardrails
- Must follow the strict order of the prerequisite sequence; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (e.g., `print_ready`).

## Output
A validated installation of `print_ready` after completing the prerequisite sequence and final components.
