---
name: dependency-cu05-cu05-r20
description: |
  Text Component Installation Sequence with Shared Dependency Chain
---

# Text Component Installation Sequence

## Purpose
Install the Text component by delegating to the shared runtime-glyph-font-text-chain dependency chain, ensuring prerequisites are met before submission.

## When to Use
When targeting `text_ready` as the final output and needing to ensure the foundational dependency chain is in place without installing unnecessary higher-level components.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`)
- No prior installations of glyph, font, or text components

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: text_ready required | provides: text_ready]
2. Submit once `text_ready` is confirmed in `available_outputs`

## Verification
- Confirm `text_ready` is present in `available_outputs` without voiding the image
- Ensure no intermediate steps failed due to missing prerequisites

## Constraints / Guardrails
- Must reuse `runtime-glyph-font-text-chain` to ensure correct dependency sequence
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations
- Do not proceed to higher-level components until this chain is fully completed

## Output
`text_ready`, serving as the foundational prerequisite for advanced components like Layout, PDF, Raster, Screen, and Print.
