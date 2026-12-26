---
name: dependency-cu01-cu01-r19
description: |
  Use a verified route to deliver `text_ready` without treating the recorded installation order as a dependency graph.
---

# Text Installation

## Purpose
Deliver `text_ready` using a verified installation route while reusing supplied and completed outputs.

## When to Use
Use when `text_ready` is requested. The route is verified from empty stock; adapt it to other starting stock only when the resulting steps are supported.

## Inputs / Expected Context
- The requested outputs and `starting_stock`.
- Successful installation receipts for the current image.

## Workflow
1. From empty stock, use the verified order: Runtime → Glyph → Font → Text. For other starting stock, plan only the missing components needed for the request, in a supported order.
2. For each proposed installation, delegate the readiness decision and receipt-based update:  
   [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: skip, proceed, or withhold decision and confirmed readiness update]
3. Submit once all requested outputs are ready.

## Verification
In the recorded empty-stock run, all four installations succeeded and the fifth call accepted delivery of `text_ready`. The run used four work units and five calls, with no inspection or other installations. This verifies a working route, not a minimal one.

## Constraints / Guardrails
- Runtime installed from empty stock. Glyph then installed with only Runtime ready, ruling out Font as a prerequisite for Glyph in this case.
- Font installed with Runtime and Glyph ready. Font-before-Glyph remains untested: Font might require Glyph, or the two might be independent once Runtime is ready.
- Text installed with Runtime, Glyph, and Font ready. The trace does not establish whether Text needs each of them, directly or indirectly, and does not establish dependencies for other targets.

## Output
A submitted image with `text_ready` and any other requested outputs ready.
