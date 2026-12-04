---
name: dependency-cu05-cu05-r06
description: |
  Provisional Skill: Glyph Installation Dependency Management with Shared Chain
---

# Glyph Installation with Shared Dependency Chain

## Purpose
Install `glyph_ready` by reusing the foundational `runtime-glyph-font-text-chain` to ensure all prerequisites are met.

## When to Use
When installing `glyph_ready` as a standalone requirement, but needing to ensure `runtime_ready` is available first.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of `glyph_ready`, `font_ready`, or `text_ready`.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: installing glyph_ready | provides: runtime, glyph, font, text dependencies]
2. Confirm `glyph_ready` is present in `available_outputs` using `inspect`.
3. Submit once `glyph_ready` is verified.

## Verification
- Confirm `glyph_ready` is present without voiding the image.
- Ensure `runtime_ready` was installed as part of the reused chain.

## Constraints / Guardrails
- Must reuse `runtime-glyph-font-text-chain` to avoid missing `runtime_ready` prerequisite.
- Do not proceed to higher-level components (e.g., `layout`, `preview`) until this chain is fully completed.
- Submit immediately after `glyph_ready` is confirmed to prevent unnecessary installations.

## Output
`glyph_ready`, achieved through the foundational `runtime-glyph-font-text-chain` installation sequence.
