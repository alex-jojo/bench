---
name: dependency-cu02-cu02-r03
description: |
  Install font_ready by reusing core installation prerequisites
---

# Font Installation with Prerequisite Chain

## Purpose
Install `font_ready` by delegating to the foundational runtime → glyph → font → text → layout dependency sequence

## When to Use
When installing `font_ready` requires the runtime → glyph → font dependency chain as a prerequisite

## Inputs / Expected Context
- Starting stock with no pre-installed components (`starting_stock` empty)
- No existing outputs in `available_outputs` for runtime, glyph, font, text, or layout

## Workflow
[reuse skill: core-installation-prerequisites | when: font installation requires runtime → glyph → font chain | provides: font_ready]

## Verification
Confirm `font_ready` is present in `available_outputs` after reusing `core-installation-prerequisites`

## Constraints / Guardrails
- Reusing `core-installation-prerequisites` ensures all dependencies (runtime, glyph, font, text, layout) are installed in sequence
- Independent installations may be reordered only if dependencies are satisfied
- Submit only when `font_ready` is confirmed

## Output
`font_ready` installed via the foundational runtime → glyph → font → text → layout sequence, ready for use as a prerequisite in higher-level installations
