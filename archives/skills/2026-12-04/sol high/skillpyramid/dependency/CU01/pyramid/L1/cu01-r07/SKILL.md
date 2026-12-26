---
name: dependency-cu01-cu01-r07
description: |
  Deliver a Layout-only order using the verified installation route from empty stock.
---

# Install and Deliver Layout

## Purpose
Deliver `layout_ready` without installing components outside the verified route.

## When to Use
Use this route for a Layout-only order with empty `starting_stock` and no prior installations. For other starting states or targets, select a route supported by the applicable prerequisite rules and evidence rather than replaying this one unchanged.

## Inputs / Expected Context
The verified route starts from an empty image, requests only `layout_ready`, and uses five work units and six calls, including submission.

## Workflow
1. Follow the verified route: **Runtime → Glyph → Font → Text → Layout**. At each proposed installation, delegate the readiness decision and receipt-based update:  
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: skip, proceed, or withhold based on current readiness and update readiness on confirmed success]
2. For future orders, plan only the installations needed for the requested outputs. Preserve known prerequisites and reorder only when independence is established. Inspect only when the current state or resources are unclear.
3. Submit once all requested outputs are ready. The verified route needed no inspection.

## Verification
Runtime succeeded from empty stock. Glyph succeeded with only Runtime ready. Font then succeeded with Runtime and Glyph ready, Text with those three ready, and Layout with all four ready. Each successful installation added its named output. The sixth call accepted the image with Layout and the four earlier outputs present. Export, PDF, Preview, Print, Raster, and Screen were absent throughout and were not needed for this delivery.

## Constraints / Guardrails
The recorded sequence is a verified plan, not a proven dependency chain. Glyph’s success before Font rules out a Font prerequisite for Glyph under these conditions. Font-before-Glyph was not tested: Font might require Glyph, or the two might be independent once Runtime is ready. The later successes likewise do not identify which earlier outputs were necessary. No shorter plan was tested, and the accepted submission does not establish acceptance for another installation history or target.

## Output
An accepted Layout-only submission with `layout_ready` and the four outputs produced earlier on the verified route.
