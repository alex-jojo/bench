---
name: dependency-cu01-cu01-r12
description: |
  Plan a Preview installation using the recorded legal prefix without assuming that the prefix is sufficient for Preview.
---

# Plan Preview Installation from Ready Outputs

## Purpose
Use the recorded Runtime-only replay to identify a legal installation prefix and rule out an insufficient state for Preview.

## When to Use
Use when `preview_ready` is requested and the Runtime-only replay is relevant to the current image.

## Inputs / Expected Context
The requested outputs, `starting_stock`, successful installation receipts, and any applicable prerequisite rules or evidence.

## Workflow
1. Plan only the requested outputs and their prerequisites. Reorder installations only when they are known to be independent.
2. Use the recorded prefix as route evidence: on the Runtime-only image, Glyph succeeded first, Font succeeded with Runtime and Glyph ready, and Text succeeded with all three ready.
3. Do not attempt Preview from that prefix alone. At step 4, with only Runtime, Glyph, Font, and Text ready and work units still available, Preview permanently voided the image for a missing prerequisite. Continue toward Preview only on a route supported by additional prerequisite rules or evidence.
4. [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: skip, proceed, or withhold the step and record confirmed readiness]

## Verification
Inspect only if the current state is unclear. Inspection costs a call and reports readiness, not dependency rules. Submit once every requested output is ready. The replay ended before submission and does not demonstrate successful delivery.

## Constraints / Guardrails
Glyph succeeded without Font, but Font before Glyph was not tested. The successful steps show that their recorded ready sets were sufficient, not which inputs Font or Text actually required. Neither the Preview failure nor the partial process score identifies what was missing, whether one or several prerequisites were missing, or which additional installation would suffice.

## Output
An evidence-backed route for the requested outputs, with submission only after all are confirmed ready.
