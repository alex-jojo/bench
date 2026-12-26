---
name: dependency-cu02-cu02-r16
description: |
  **Provisional Skill:** Ensures the required output `raster_ready` is explicitly installed, delegating dependency management to a shared installation sequence pattern.
---

# Provisional Skill: Ensure Raster Ready

## Purpose
A reusable pattern to enforce direct installation of the required output `raster_ready` by delegating to a shared installation sequence with dependency constraints.

## When to Use
When the work order explicitly requires `raster_ready` and no indirect fulfillment through other components is valid.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output `raster_ready`
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: required output is raster_ready | provides: structured dependency-ordered installation]

## Verification
- `raster_ready` must be present in available_outputs
- No component installed without its prerequisite
- No indirect fulfillment through unrelated installations

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with `raster_ready` explicitly installed, producing the required output.
