---
name: dependency-cu05-cu05-r05
description: |
  Provisional Skill: Glyph Installation Dependency
---

### Provisional Skill: Glyph Installation Dependency  
**Observations Establish:**  
- Installing `glyph_ready` requires prior installation of `runtime_ready`. The trajectory shows `install_runtime` (producing `runtime_ready`) was completed before `install_glyph` succeeded.  
- The order of operations (`install_runtime` → `inspect` → `install_glyph` → `submit_installation`) aligns with the rule that missing prerequisites (e.g., `runtime_ready`) invalidate installation attempts.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Installing `glyph_ready` without first installing `runtime_ready` would void the image (as evidenced by the successful dependency chain here).  
- **Untested:** Whether other components (e.g., `layout_ready`, `export_ready`) also require `runtime_ready` as a prerequisite. This trajectory only confirms `runtime_ready` is necessary for `glyph_ready`.  

**Notes:**  
- A single example cannot confirm universal dependencies (e.g., `runtime_ready` as a prerequisite for all components).  
- Alternative explanations: `runtime_ready` might be a general foundation for multiple components, but this requires further testing.  
- Reuse `runtime_ready` if present in `starting_stock` to avoid redundant installations.

[reuse skill: runtime-glyph-font-text-chain | when: installing glyph | provides: glyph_ready via foundational dependency chain]

## Purpose
Ensure `glyph_ready` is available by reusing the foundational dependency chain that includes runtime, glyph, font, and text.

## When to Use
When installing `glyph_ready` and needing to ensure the foundational dependencies (runtime, glyph, font, text) are in place.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `runtime_ready` if available in `starting_stock`).
- No prior installations of glyph, font, or text components.

## Workflow
1. Reuse the `runtime-glyph-font-text-chain` skill to install the foundational dependencies in sequence.
2. Confirm `glyph_ready` is available in `available_outputs`.

## Verification
- Confirm `glyph_ready` is present in `available_outputs` without voiding the image.
- Ensure the foundational chain was completed successfully (via `text_ready` verification in the reused skill).

## Constraints / Guardrails
- Must reuse `runtime-glyph-font-text-chain` to avoid redundant installations and ensure dependency order.
- Do not proceed to higher-level components (e.g., Layout, PDF) until this chain is fully completed.
- If `runtime_ready` is already present in `starting_stock`, the chain will skip redundant steps.

## Output
`glyph_ready`, available as part of the completed `runtime-glyph-font-text-chain` dependency sequence.
