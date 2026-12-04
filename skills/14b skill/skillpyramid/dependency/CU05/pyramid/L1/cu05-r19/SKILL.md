---
name: dependency-cu05-cu05-r19
description: |
  Text Installation Dependency Chain (Delegates to Shared Chain)
---

# Text Installation Dependency Chain

## Purpose
Delegate to the `runtime-glyph-font-text-chain` shared capability to achieve `text_ready` as a foundational prerequisite for higher-level components.

## When to Use
When preparing text dependencies as part of a larger installation workflow requiring Runtime → Glyph → Font → Text prerequisites.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of glyph, font, or text components.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: preparing text dependencies | provides: text_ready]
2. Submit once `text_ready` is confirmed.

## Verification
- Confirm `text_ready` is present in `available_outputs` without voiding the image.
- Ensure no intermediate steps failed due to missing prerequisites.

## Constraints / Guardrails
- Rely on the shared chain's constraints: must install components in the exact sequence runtime → glyph → font → text. Skipping any step risks irreversible failure.
- Reuse `runtime_ready` if already present in `starting_stock` to avoid redundant installations.
- Do not proceed to higher-level components (e.g., Layout, PDF) until this chain is fully completed.

## Output
`text_ready`, serving as the foundational prerequisite for advanced components like Layout, PDF, Raster, Screen, and Print.
