---
name: dependency-cu06-cu06-r03
description: |
  **Provisional Skill:**
---

The trajectory confirms that installing the `Runtime`, `Glyph`, and `Font` components in sequence achieves the required output `font_ready`. Observations show that each installation step is valid, with no irreversible failures, and the final submission is accepted. This skill delegates to the shared prerequisite sequence for validation.

# Provisional Skill

## Purpose
A reusable atomic skill that delegates to the shared prerequisite installation sequence to achieve `font_ready`.

## When to Use
When installing `Font` after `Runtime` and `Glyph` as part of a validated sequence.

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: installing Font after Runtime and Glyph | provides: runtime_ready, glyph_ready, font_ready]

## Verification
- Confirm `font_ready` is achieved through the sequence of installations.
- Validate that higher-level components (e.g., `export_ready`) can be installed successfully after this sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (e.g., `export_ready`).

## Output
A validated sequence of installations enabling the installation of dependent components like `export_ready` and `pdf_ready`.
