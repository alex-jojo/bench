---
name: dependency-cu02-cu02-r08
description: |
  Layout Installation Prerequisites with Core Dependency Sequence
---

# Layout Installation Prerequisites with Core Dependency Sequence

## Purpose
Ensure layout_ready is achieved by reusing the foundational runtime → glyph → font → text → layout installation sequence, while maintaining awareness of untested prerequisites for preview-related components.

## When to Use
When installing layout_ready as a prerequisite for higher-level tasks, particularly when the core dependency chain (runtime, glyph, font, text, layout) must be explicitly enforced.

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
[reuse skill: core-installation-prerequisites | when: installing layout_ready | provides: runtime → glyph → font → text → layout sequence]

## Verification
Confirm `layout_ready` is present in `available_outputs` and that the core dependency sequence was successfully completed (via inspection of `episode_completed_operations`).

## Constraints / Guardrails
- Reinstalling components from the core sequence will void the image (delegated to core-installation-prerequisites constraints)
- Must ensure dependencies are satisfied before attempting layout installation
- Preview-related components (e.g., `preview_ready`) have untested prerequisites not covered by this sequence

## Output
`layout_ready` installed with all foundational dependencies (runtime, glyph, font, text) properly sequenced and available for use in higher-level installations
