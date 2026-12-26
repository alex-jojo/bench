---
name: dependency-cu05-cu05-r16
description: |
  Raster Installation with Reused Base Dependencies
---

### Raster Installation with Reused Base Dependencies

**Observed Rules & Applicability:**
- **Raster installation succeeds** when the base dependency chain (Runtime → Glyph → Font → Text) is installed via reuse reference, followed by Layout and Raster installations. The required output `raster_ready` was achieved after installing `install_raster` (step 3).
- **Installation failure occurs** when attempting to install a component with unmet prerequisites. The attempt to install `preview_ready` (step 4) failed due to `missing_processing_prerequisite`, indicating Preview depends on uninstalled or unverified components.

**Evidence-Ruled-Out Possibility:**
- Installing `preview_ready` **without verifying dependencies** (e.g., `export_ready`, `layout_ready`, or `runtime_ready`) is invalid. The trajectory confirms this failure is irreversible.

**Untested Possibilities:**
- Whether `preview_ready` depends on `export_ready` or other components not installed in this case. The evidence does not confirm or refute this.
- Whether reordering installations (e.g., installing `export_ready` before `preview_ready`) could resolve the prerequisite issue.

**Preserved Alternatives:**
- Focus on installing only components required for `raster_ready` (Layout, Raster) after reusing the base chain. 
- Use `inspect` to verify prerequisites for any component before installation, especially when dependencies are unclear. 

**Note:** A single trajectory cannot confirm universal dependencies. Always validate prerequisites for new components independently.

## Purpose
Install Raster component with reused foundational dependencies (Runtime → Glyph → Font → Text) and additional Layout prerequisite.

## When to Use
When setting up Raster installation after confirming the base dependency chain is already installed or needs to be installed first.

## Inputs / Expected Context
- Starting image with no ready outputs (or reuse `text_ready` if available in `starting_stock`).
- No prior installations of layout or raster components.

## Workflow
1. [reuse skill: runtime-glyph-font-text-chain | when: base dependencies needed | provides: text_ready]
2. Install `install_layout` to produce `layout_ready`.
3. Install `install_raster` to produce `raster_ready`.
4. Submit once `raster_ready` is confirmed.

## Verification
- Confirm `text_ready` is present via reused skill and `layout_ready` is installed before attempting `raster_ready`.
- Ensure no intermediate steps failed due to missing prerequisites.

## Constraints / Guardrails
- Must reuse the base dependency chain skill before installing Layout and Raster. Skipping this step risks irreversible failure.
- Reuse `text_ready` if already present in `starting_stock` to avoid redundant installations.
- Do not proceed to Raster installation until Layout is fully completed.

## Output
`raster_ready`, requiring prior completion of the Runtime-Glyph-Font-Text chain and Layout installation.
