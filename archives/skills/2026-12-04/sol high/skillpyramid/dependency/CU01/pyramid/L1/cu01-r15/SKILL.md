---
name: dependency-cu01-cu01-r15
description: |
  Complete a Raster-only work order using the verified empty-image route and check readiness before each installation.
---

# Raster Installation — Provisional Skill

## Purpose
Produce and submit `raster_ready` without installing unrelated components.

## When to Use
Use for Raster-only work orders. The complete route was verified from an empty image.

## Inputs / Expected Context
The required output, `starting_stock`, successful installation receipts, and remaining work units.

## Workflow
1. For an empty image, follow the verified route: `install_runtime` → `install_glyph` → `install_raster`.
2. Before each proposed installation, apply the readiness check and use its decision to skip, proceed, or withhold the step.  
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a readiness decision and an updated ready set]
3. Inspect only when readiness or remaining resources are unclear. Call `submit_installation` once all requested outputs are ready.

## Verification
In the verified run, Runtime installed from empty stock, Glyph installed with only `runtime_ready`, and Raster installed with only `runtime_ready` and `glyph_ready`. Each installation added its named output, and submission accepted the image. The run used four calls and three work units; no other component was needed.

## Constraints / Guardrails
The route is sufficient, not a proven minimal dependency chain. The run did not test Glyph without Runtime, Raster without either predecessor, or submission with Raster already in stock. It did not establish whether Raster requires Runtime directly or whether Runtime is only an upstream prerequisite. Install only components needed for the requested outputs, and reorder steps only when they are known to be independent.

## Output
An accepted Raster-only submission with `raster_ready` available.
