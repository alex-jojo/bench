---
name: dependency-cu01-cu01-r16
description: |
  Follow the demonstrated route to Raster and submit once Raster is ready.
---

# Reach Raster and Submit

## Purpose
Complete a Raster-only work order without installing components beyond the requested output.

## When to Use
Use when `raster_ready` is the only requested output. The demonstrated route starts with only `runtime_ready` supplied.

## Inputs / Expected Context
Use the work order’s `required_output`, `starting_stock`, and successful installation receipts for the current image.

## Workflow
1. If `raster_ready` is already available, submit without installing anything.
2. With only `runtime_ready` supplied, follow the demonstrated route: **Glyph → Font → Text → Raster**. Before each proposed step, apply this check:  
   [reuse skill: check-installation-readiness | when: before each proposed installation | provides: skip, proceed, or withhold and update readiness after confirmed success]
3. Submit as soon as `raster_ready` is present. Do not continue to Screen or PDF.

## Verification
In the recorded run, Glyph succeeded before Font and Text were ready, and Raster became ready at step 4 without Screen or PDF. Submitting at that point would have followed the public instructions, but it was not tried. Neither submission acceptance nor the minimum call count was demonstrated.

## Constraints / Guardrails
The trace does not establish whether Runtime was required, whether any of the four installs could be omitted, or whether another order would work. Reorder only when the steps are known to be independent.

Screen succeeded at step 5, but that does not establish that it required Raster. The PDF attempt at step 6 voided the image for an unidentified missing processing prerequisite despite Runtime, Glyph, Font, Text, Raster, and Screen being ready. That failure was not a rejection of Raster at submission.

## Output
A Raster-only work image submitted once `raster_ready` is confirmed.
