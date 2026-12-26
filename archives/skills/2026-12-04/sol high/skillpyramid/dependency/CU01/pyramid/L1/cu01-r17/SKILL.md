---
name: dependency-cu01-cu01-r17
description: |
  Plan a Screen-only installation using a verified route from an empty image and reuse outputs that are already ready.
---

# Plan a Screen Installation from Known Ready Outputs

## Purpose
Complete a Screen-only work order without unnecessary installations or unsafe guesses about prerequisites.

## When to Use
Use when `screen_ready` is the only requested output and the image is empty or has supplied or previously completed outputs.

## Inputs / Expected Context
The work order’s `starting_stock`, any successful installation receipts for the current image, and applicable prerequisite rules or verified trace evidence.

## Workflow
1. For the recorded empty image, follow the verified route: **Runtime → Glyph → Font → Text → Screen → submit**.
2. For a partially ready image, reuse supplied and completed outputs. Install only missing components needed for the request, and reorder steps only when they are known to be independent.
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a skip, proceed, or withhold decision and readiness updates on confirmed success]
3. Submit once all requested outputs are ready.

## Verification
In the recorded run, each of the five installations made its named output ready without voiding the image, and the sixth call accepted the Screen-only submission. The run used five work units and six calls, with no inspection or installation of Layout, Export, PDF, Preview, Print, or Raster.

## Constraints / Guardrails
The verified route is a legal order, not a proven dependency chain or minimum. Runtime installed with no ready outputs. Glyph installed before Font, so `font_ready` was not required for Glyph in that state. Installing Font before Glyph was not tested: Font might require Glyph, or the two might be independent once Runtime is ready. Text was ready before Screen, but the trace does not establish which earlier outputs Screen requires directly, indirectly, or at all. The trace does not establish requirements for other targets or independently verify acceptance when Screen is supplied in `starting_stock`.

## Output
A Screen-only submission made once `screen_ready` is confirmed.
