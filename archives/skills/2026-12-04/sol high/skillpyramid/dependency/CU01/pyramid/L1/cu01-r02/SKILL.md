---
name: dependency-cu01-cu01-r02
description: |
  Plan locked-component installations from supplied stock using established dependencies and the recorded Glyph, Raster, and Export outcomes.
---

# Plan Locked-Component Installations from Supplied Stock

## Purpose
Choose a route that produces every requested output without installing unrelated components or treating the replay as a complete dependency graph.

## When to Use
Use when planning a supplier-locked installation order from supplied stock, especially when the recorded Glyph, Raster, or Export steps are relevant.

## Inputs / Expected Context
The order’s `starting_stock` and `required_output`, established prerequisite rules, and any installation receipts or inspection results for the current image.

## Workflow
1. Work backward from `required_output` to identify the missing requested outputs and the prerequisites needed to produce them. Order steps by established dependencies; reorder only steps known to be independent.
2. [reuse skill: check-installation-readiness | when: checking a proposed installation | provides: skip, proceed, or withhold decision and readiness update after confirmed success]
3. Do not use the recorded Runtime–Glyph–Raster state as a sufficient route to Export. If Export is requested, proceed only on a route supported by other applicable evidence or rules.
4. Submit once every requested output is ready. Do not install unrelated outputs. Inspect only when state needs checking: inspection costs a call but no work unit.

## Verification
- Glyph installed at step 1 with only Runtime supplied. Inspection at step 2 confirmed that Runtime and Glyph were ready and that Glyph was the only installation recorded in the episode.
- Raster installed successfully at step 3. The replay did not test whether Glyph could install without Runtime or whether Raster could install without Glyph.
- At step 4, Export voided the image because a processing prerequisite was missing. Runtime, Glyph, and Raster were ready in the recorded sequence, but the failure did not identify the missing prerequisite or establish whether Glyph or Raster was necessary for Export. Raster’s unchanged process score does not settle its role.

## Constraints / Guardrails
Use the replay as evidence of which recorded states were sufficient or insufficient for specific steps, not as proof of a complete dependency graph. The replay ended at installation failure and provides no evidence about submission acceptance.

## Output
A route limited to the installations needed for the requested outputs, with submission once all requested outputs are ready.
