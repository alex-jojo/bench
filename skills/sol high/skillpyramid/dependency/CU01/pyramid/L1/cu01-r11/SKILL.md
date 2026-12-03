---
name: dependency-cu01-cu01-r11
description: |
  Install and submit Preview using the recorded successful route for a Preview-only order with empty starting stock.
---

# Install and Submit Preview

## Purpose
Complete a Preview-only work order using a proven route for empty starting stock.

## When to Use
Use this route when Preview is the only requested output and `starting_stock` is empty.

## Inputs / Expected Context
The requested outputs, `starting_stock`, and installation receipts for the current image.

## Workflow
1. For empty stock, follow the recorded installation order: **Runtime → Glyph → Font → Text → Screen → Preview**.
2. Check each proposed step before making an installation call. For future orders, reuse ready outputs and install only missing components needed for the requested outputs.  
   [reuse skill: check-installation-readiness | when: before each proposed installation | provides: skip, proceed, or withhold decision and readiness updates on confirmed success]
3. Reserve one call for submission. Submit once all requested outputs are ready.

## Verification
In the recorded run, all six installations succeeded and submission was accepted on step 7. The route used six work units and seven calls, with no inspection. Export, Layout, PDF, Print, and Raster were absent throughout, so none was needed for that delivery.

## Constraints / Guardrails
The trace establishes a sufficient route, not a complete dependency graph or a proven minimum. Each installation succeeded with only the preceding outputs ready. Runtime needed no other listed output in that run, and Glyph did not need Font. Whether Font needs Glyph or Screen needs Text remains unresolved. Shorter routes and alternative orderings were not tested; reorder only when the affected steps are known to be independent.

## Output
A submitted work image with `preview_ready`.
