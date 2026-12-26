---
name: dependency-cu06-cu06-r15
description: |
  Provisional Skill: Raster Installation Sequence
---

# Raster Installation Sequence

## Purpose
Install the Raster component (`raster_ready`) by delegating prerequisite validation and sequential installation to a shared atomic operation.

## When to Use
When installing the Raster component requiring sequential dependencies: `runtime` → `glyph` → `font` → `text` → `layout` → `raster`.

## Inputs / Expected Context
- Target component: `raster_ready`
- Current `available_outputs` from the work image
- `starting_stock` containing pre-installed components

## Workflow
[reuse skill: validate-and-install-dependency-chain | when: installing raster component | provides: prerequisite validation and sequential installation]

## Verification
- Confirm `raster_ready` is present in `available_outputs` after execution
- Ensure no intermediate steps trigger "missing_processing_prerequisite" errors
- Validate submission occurs only after `raster_ready` is explicitly ready

## Constraints / Guardrails
- Do not install components out of the required sequence (`runtime` → `glyph` → `font` → `text` → `layout` → `raster`)
- Avoid redundant installations of already-present components
- Submit immediately after achieving `raster_ready` to prevent unnecessary actions

## Output
A work image where `raster_ready` is installed with all required prerequisites validated and sequentially installed according to the observed dependency chain.
