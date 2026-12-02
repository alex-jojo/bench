---
name: dependency-cu06-cu06-r09
description: |
  **Provisional Skill:**
---

To achieve `pdf_ready`, delegate prerequisite installations to a reusable sequence skill, then install dependent components.

# Provisional Skill

## Purpose
A skill that leverages a reusable installation sequence to enable dependent components like `pdf_ready` and `export_ready`.

## When to Use
When installing components that require a validated sequence of prerequisite installations (e.g., `pdf_ready`, `export_ready`).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence_complete]
2. [reuse skill: install_export | when: after sequence | provides: export_ready]
3. [reuse skill: install_pdf | when: after sequence | provides: pdf_ready]
4. [reuse skill: install_print | when: after sequence | provides: print_ready]
5. [reuse skill: install_raster | when: after sequence | provides: raster_ready]

## Verification
- Confirm `sequence_complete` is achieved through the prerequisite-installation-sequence skill.
- Validate that dependent components (`export_ready`, `pdf_ready`, etc.) can be installed successfully after the sequence.

## Constraints / Guardrails
- Must follow the sequence skill's strict order; skipping any step voids the image.
- Cannot install dependent components without completing the sequence.
- Single-use installations; reinstallation of already ready components is invalid.

## Output
A validated installation sequence enabling dependent components like `pdf_ready` and `export_ready`.
