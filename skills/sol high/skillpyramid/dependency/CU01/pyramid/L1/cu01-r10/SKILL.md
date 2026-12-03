---
name: dependency-cu01-cu01-r10
description: |
  Plan the shortest installation route supported by confirmed prerequisites, using the recorded Glyph, Raster, and PDF outcomes without assuming unproven dependencies.
---

# Plan from Confirmed Prerequisites

## Purpose
Use the recorded outcomes to choose a safe route to the requested outputs without treating the trace as a complete dependency map.

## When to Use
Use when planning a supplier-locked installation order and evaluating what the recorded Glyph, Raster, and PDF steps establish.

## Inputs / Expected Context
The requested outputs, `starting_stock`, successful receipts for the current image, remaining work units, and applicable prerequisite rules and trace evidence.

## Workflow
1. Plan the shortest route supported by known prerequisites. Reuse ready outputs, install only missing components needed for the requested outputs, and reorder steps only when they are known to be independent.
2. Apply the trace evidence narrowly:
   - **Glyph and Raster succeeded in the recorded order.** Step 1 installed Glyph with only `runtime_ready` supplied. Step 2 inspected the image and confirmed Glyph was the only installation so far. Step 3 installed Raster with Runtime and Glyph ready. This does not establish that Glyph requires Runtime or that Raster requires Glyph: neither step was tested without those inputs.
   - **Runtime, Glyph, and Raster were insufficient for PDF in that state.** Step 4 attempted PDF with all three outputs ready and work units remaining. A missing processing prerequisite voided the image. This rules out the recorded sequence as a complete PDF plan, but does not identify what was missing or establish whether Glyph or Raster is necessary for PDF. Raster’s unchanged process score does not settle its relevance.
3. [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a skip, proceed, or withhold decision and a readiness update on confirmed success]
4. Submit once every requested output is ready.

## Verification
Use inspection only when it resolves uncertainty about the current image state. It costs a call, installs nothing, and does not establish dependency rules. The recorded run ended before submission and establishes no further acceptance condition.

## Constraints / Guardrails
Do not treat a successful step as proof that every preceding output was required. The failed PDF step rules out the observed state as sufficient; it does not justify a different route without supporting evidence.

## Output
The requested outputs submitted through the shortest supported route, or an unconfirmed step withheld rather than tested on the image.
