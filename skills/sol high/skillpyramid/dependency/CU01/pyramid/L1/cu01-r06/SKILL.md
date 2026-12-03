---
name: dependency-cu01-cu01-r06
description: |
  Reuse starting stock and install only what is needed for the requested outputs.
---

# Reuse Starting Stock and Stop at the Requested Outputs

## Purpose
Choose the shortest supported installation route and submit as soon as all requested outputs are ready.

## When to Use
Use this skill when planning from supplied stock, especially for a Glyph-only request with Runtime-only stock.

## Inputs / Expected Context
The work order’s `required_output` and `starting_stock`, any successful receipts for the current image, and the applicable prerequisite rules or trace evidence.

## Workflow
1. Select a route that installs only missing requested outputs and their supported prerequisites.
2. Apply the readiness check to each proposed installation.  
   [reuse skill: check-installation-readiness | when: before a proposed installation and after its receipt | provides: readiness tracking and a skip, proceed, or withhold decision]
3. For a Glyph-only request with only `runtime_ready` supplied, the shortest route is `install_glyph` → `submit_installation`. The recorded Raster, Font, Text, and Preview attempts were outside that request.

## Verification
- **Glyph:** Step 1 produced `glyph_ready` with only `runtime_ready` supplied. No other listed component was required under those conditions. Whether Glyph can install without Runtime is untested.
- **Raster, Font, and Text:** Steps 2–4 succeeded in that order. Raster succeeded before Font or Text was ready, and Font succeeded before Text was ready. The recorded order was legal; the trace does not establish that the earlier components were necessary or that the order can be reversed.
- **Preview:** Step 5 voided the image for a missing prerequisite even though Runtime, Glyph, Raster, Font, and Text were ready and work units remained. If prerequisites are readiness flags for other listed components, at least one of Export, Layout, PDF, Print, or Screen was missing, but the receipt does not identify which or how many. The episode failed on Preview, not on Glyph or submission; submission was never attempted.

## Constraints / Guardrails
Reorder installations only when they are known to be independent. Skip inspection when the current state is already clear. Do not continue installing once every requested output is ready.

## Output
A work image submitted with all requested outputs ready and no unnecessary installations.
