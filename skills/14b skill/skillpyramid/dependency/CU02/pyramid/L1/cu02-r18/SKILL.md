---
name: dependency-cu02-cu02-r18
description: |
  Screen Installation Dependency with Prerequisite Sequence
---

# Screen Installation Dependency with Prerequisite Sequence

## Purpose
Install screen component while ensuring required foundational dependencies (runtime → glyph → font → text → layout) are first installed through a reusable sequence.

## When to Use
When installing `screen_ready` requires verifying the foundational dependency chain is complete before attempting installation.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
1. [reuse skill: core-installation-prerequisites | when: prerequisite sequence needed | provides: runtime → glyph → font → text → layout installation]
2. Install `install_screen` → produces `screen_ready`

## Verification
Confirm `screen_ready` is present in `available_outputs` after execution, with all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) already installed through the reused sequence.

## Constraints / Guardrails
- Must complete the core-installation-prerequisites sequence before attempting `install_screen`
- Layout is strictly required for Screen installation (no substitution by other components)
- Reinstalling already-ready components from the core sequence will void the image
- Screen installation will fail if Layout is not explicitly present in `available_outputs`

## Output
`screen_ready` installed successfully after verifying the foundational dependency chain is complete through the core-installation-prerequisites sequence.
