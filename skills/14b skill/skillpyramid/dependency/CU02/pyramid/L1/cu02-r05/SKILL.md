---
name: dependency-cu02-cu02-r05
description: |
  Reuse core installation prerequisites for glyph dependency
---

# Glyph Installation Dependency (Revised)

## Purpose
Delegate to the foundational runtime → glyph → font → text → layout installation sequence as a prerequisite for glyph-related operations.

## When to Use
When installing the `Glyph` component and needing to ensure its prerequisite dependencies (runtime, font, text, layout) are satisfied through the shared foundational sequence.

## Inputs / Expected Context
- No pre-installed components in `starting_stock`
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
[reuse skill: core-installation-prerequisites | when: installing glyph | provides: runtime → glyph → font → text → layout sequence]

## Verification
Confirm `glyph_ready` is present in `available_outputs` after core prerequisite sequence execution.

## Constraints / Guardrails
- The core prerequisite sequence must be completed before attempting glyph-specific operations
- Reinstalling already-ready components from the sequence will void the image
- The sequence must be executed in strict order to satisfy dependencies

## Output
`glyph_ready` confirmed as part of the completed foundational component sequence
