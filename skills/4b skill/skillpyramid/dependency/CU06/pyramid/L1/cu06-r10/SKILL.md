---
name: dependency-cu06-cu06-r10
description: |
  **Provisional Skill:** Ensures prerequisite installations are completed before attempting to install pdf_ready, using a shared sequence skill.
---

# Provisional Skill: PDF Ready Installation

## Purpose
Ensures prerequisite installations are completed before attempting to install pdf_ready, using a shared sequence skill.

## When to Use
When installing pdf_ready and verifying that all prerequisite components (runtime, glyph, font, text, layout, pdf) are installed in sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).
- The prerequisite-installation-sequence skill must be successfully executed before this skill.

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: validated prerequisite sequence]
2. [reuse skill: install_pdf | when: after prerequisite sequence | provides: pdf_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that pdf_ready can be installed successfully after the sequence.

## Constraints / Guardrails
- Must be executed after the prerequisite-installation-sequence skill is completed.
- The sequence skill must be successfully executed; otherwise, this skill cannot proceed.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (pdf_ready).

## Output
A validated installation of pdf_ready after completing the prerequisite installation sequence.
