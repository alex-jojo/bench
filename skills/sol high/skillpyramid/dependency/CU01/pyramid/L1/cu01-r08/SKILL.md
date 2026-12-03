---
name: dependency-cu01-cu01-r08
description: |
  Follow the demonstrated route to Layout from Runtime-only stock and submit as soon as the requested output is ready.
---

# Stop at the Requested Output

## Purpose
Complete a Layout-only order without spending calls on installations after Layout is ready.

## When to Use
Use for a Layout-only order with `runtime_ready` as the only supplied output.

## Inputs / Expected Context
Use the order’s requested outputs, `starting_stock`, and successful installation receipts for the current image.

## Workflow
1. For the recorded Runtime-only starting state, follow the demonstrated route: **Glyph → Font → Text → Layout**.
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a skip, proceed, or withhold decision and an update on confirmed success]
2. Once every requested output is ready, submit. In the recorded route, Layout was ready after four installations. For the same Layout-only order, submit at that point for five calls total, with no inspection needed. Raster succeeded at step 5 of the replay but was outside the order’s scope.

## Verification
Confirm that `layout_ready` is ready before submitting. The replay confirmed Layout installation at step 4 but did not submit, so submission acceptance was not observed.

## Constraints / Guardrails
- Glyph succeeded with only Runtime ready, so Font did not need to precede Glyph in that case. The route establishes sufficiency, not minimality: it does not show that Runtime was necessary for Glyph, that Glyph was necessary for Font, or that every earlier output was necessary for Text or Layout. Reversing Glyph and Font was not tested, and a shorter route was not ruled out.
- At step 6, Preview voided the image for a missing prerequisite even though Runtime, Glyph, Font, Text, Layout, and Raster were ready and work units remained. That ready set was insufficient for Preview under the recorded conditions. The failure does not identify the missing output or combination, establish whether Raster was required, or invalidate the earlier successful installations as evidence.

## Output
A submitted Layout-only work image, with no out-of-scope installations.
