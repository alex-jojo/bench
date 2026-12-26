---
name: dependency-cu01-cu01-r14
description: |
  Plan the fewest locked installations needed for the requested outputs without treating one observed sequence as a mandatory dependency chain.
---

# Plan Locked Installations from Confirmed Prerequisites

## Purpose
Work backward from the requested outputs to identify only the installations needed to complete the order.

## When to Use
Use when planning a locked-component work order from supplied outputs, prerequisite rules, and installation receipts.

## Inputs / Expected Context
`starting_stock`, `required_output`, applicable prerequisite rules, and any installation receipts for the current image.

## Workflow
1. Work backward from `required_output`. Plan only missing requested components and the prerequisites needed to produce them. Reorder steps only when their independence is known.
2. [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: a skip, proceed, or withhold decision from known readiness, with updates after confirmed success]
3. Submit as soon as every requested output is confirmed ready.

## Verification
An inspection costs one call. It reports current outputs and successful operations from this order, not the supplier’s earlier work. Confirm readiness for every requested output before submitting.

## Constraints / Guardrails
- **Observed legal steps:** With only Runtime supplied, Glyph succeeded at step 1. Raster succeeded with Runtime and Glyph at step 2. Font succeeded with those outputs plus Raster at step 3. Text succeeded with those outputs plus Font at step 4. Each recorded state was sufficient for its next successful step. Raster succeeded without Font or Text ready, but Raster without Glyph and Font before Raster were not tested. Do not infer a mandatory dependency chain from this sequence.
- **Observed failure:** Export voided the image at step 5 even though Runtime, Glyph, Raster, Font, and Text were ready and work units remained. The receipt identified a missing processing prerequisite but did not identify which prerequisite was missing or whether more than one was missing. It does not establish that Print requires Export. Print was never attempted and no submission occurred, so this run establishes no successful delivery path.

## Output
A minimal supported installation route and, once every requested output is ready, a submitted work image.
