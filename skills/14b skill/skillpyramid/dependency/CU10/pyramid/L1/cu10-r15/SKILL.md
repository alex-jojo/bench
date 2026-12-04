---
name: dependency-cu10-cu10-r15
description: |
  Install Raster component with verified dependencies using shared prerequisite verification logic
---

# Raster Installation Dependency Chain with Prerequisite Verification

## Purpose
Install Raster component with verified dependencies using shared prerequisite verification logic

## When to Use
When installing Raster component to ensure all dependencies (Runtime, Glyph, Font, Text) are properly verified and installed in sequence

## Inputs / Expected Context
- available_outputs list
- Target component: Raster
- Starting_stock state
- Remaining work units

## Workflow
1. [reuse skill: prerequisite-verification-sequence | when: before installing Raster component | provides: prerequisite verification for Raster installation]
2. Install Runtime component if not already present in available_outputs
3. Install Glyph component if not already present in available_outputs
4. Install Font component if not already present in available_outputs
5. Install Text component if not already present in available_outputs
6. Install Raster component after all dependencies are confirmed

## Verification
Confirm prerequisite verification sequence succeeded and `raster_ready` is present in available_outputs without triggering image voiding conditions

## Constraints / Guardrails
- Follow prerequisite-verification-sequence constraints: never reuse outputs without first inspecting their availability
- Maintain installation order: Runtime → Glyph → Font → Text → Raster
- Ensure work units are available before attempting installation
- Do not install components already present in available_outputs

## Output
Confirmed `raster_ready` output with all prerequisite components properly installed in sequence
