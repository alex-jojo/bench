---
name: dependency-cu01-cu01-r09
description: |
  Use a verified installation route to prepare and submit a PDF-only work order without installing unrelated components.
---

# Install and Submit PDF

## Purpose
Prepare `pdf_ready` and submit the work image using a route verified from empty stock.

## When to Use
Use when PDF is the only requested output. If the image already has some outputs ready, reuse them and check that the current state supports each remaining installation.

## Inputs / Expected Context
- `required_output`, `starting_stock`, and any successful installation receipts for the current image.
- The recorded PDF-only run from empty stock: Runtime → Glyph → Font → Text → Layout → PDF → submission.

## Workflow
1. From empty stock, follow the recorded route. With supplied or completed outputs, install only what is still needed for PDF, preserving prerequisites for later steps. Reorder steps only when independence is established.
2. [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a skip, proceed, or withhold decision and a ready-set update on confirmed success]
3. Inspect only if the current state or remaining resources are unclear; inspection costs a call. Reserve a call for submission and submit once `pdf_ready` is confirmed.

## Verification
The recorded run confirmed all six installation outputs and accepted the PDF-only order on call seven. It used six work units and no inspection. On the current order, verify that `pdf_ready` is available before submitting and that the submission is accepted.

## Constraints / Guardrails
- Runtime installed from empty stock. Glyph installed before Font, so Font was not a prerequisite for Glyph in the recorded run. The reverse order was not tested: Font might require Glyph, or they might be independent.
- The recorded route does not distinguish direct prerequisites from transitive or redundant inputs, and it was not shown to be shortest.
- PDF was accepted without Export, Preview, Print, Raster, or Screen. Do not add them to this PDF-only route; their dependencies and their roles in other delivery goals were not tested.

## Output
An accepted PDF-only work order with `pdf_ready` on the submitted image.
