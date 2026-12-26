---
name: dependency-cu05-cu05-r12
description: |
  Preview Installation Dependency with Reused Base Chain
---

# Preview Installation Dependency with Reused Base Chain

## Purpose
Install `preview_ready` by first reusing the foundational runtime-glyph-font-text dependency chain, then installing layout and preview components.

## When to Use
When installing `preview_ready` and needing to ensure the base dependency chain (runtime → glyph → font → text) is already satisfied.

## Inputs / Expected Context
- Starting image with `runtime_ready` already present (from prior installation or starting_stock)
- No prior installation of `layout_ready` or `preview_ready`

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies required | provides: text_ready]
2. Install `install_layout` to produce `layout_ready`
3. Install `install_preview` to produce `preview_ready`
4. Submit installation once `preview_ready` is confirmed

## Verification
- Confirm `preview_ready` is present in `available_outputs` without voiding the image
- Ensure `layout_ready` was successfully installed before attempting `install_preview`

## Constraints / Guardrails
- The base dependency chain must be completed before installing `layout_ready`
- Do not attempt `install_preview` without first confirming `layout_ready` is present
- Reuse of the base chain assumes `runtime_ready` is already available in the starting image

## Output
`preview_ready` with verified dependency chain completion
