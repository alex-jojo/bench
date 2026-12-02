---
name: dependency-cu02-cu02-r15
description: |
  **Provisional Skill:** Ensures raster_ready is achieved by following dependency constraints through a reusable installation sequence.
---

# Provisional Skill: Raster Installation with Dependency Constraints

## Purpose
Ensures raster_ready is achieved by following dependency constraints through a reusable installation sequence.

## When to Use
When raster_ready is required and dependency constraints (runtime_ready, glyph_ready) must be satisfied.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., runtime_ready)
- Required output: raster_ready
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: raster_ready | provides: dependency-ordered installation sequence]

## Verification
- All components in the sequence must be installed in order
- Final output (raster_ready) must be present in available_outputs
- No component installed without its prerequisite

## Constraints / Guardrails
- Components must be installed in the specified order
- Cannot install a component already ready
- Cannot install a component with missing prerequisites
- Single-use installation prevents irreversible image voiding

## Output
A completed installation sequence with all required components installed in dependency order, producing raster_ready.
