---
name: dependency-cu06-cu06-r02
description: |
  **Provisional Skill:** Ensures prerequisite installations are completed before installing export_ready, preventing failed attempts due to missing dependencies.
---

# Provisional Skill: Dependency-CU06-CU06-R02

## Purpose
A skill that ensures the prerequisite installation sequence is completed before attempting to install export_ready, preventing failed installations due to unmet dependencies.

## When to Use
When attempting to install export_ready after verifying that the prerequisite installation sequence (runtime, glyph, font, text, layout, pdf) has been successfully completed.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).
- The prerequisite-installation-sequence skill must be fully executed before this skill proceeds.

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence of runtime, glyph, font, text, layout, pdf]
2. [reuse skill: install_export | when: after sequence | provides: export_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that export_ready is installed successfully after the sequence is complete.

## Constraints / Guardrails
- Must follow the prerequisite-installation-sequence strictly; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated installation of export_ready after completing the prerequisite installation sequence.
