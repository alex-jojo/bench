---
name: dependency-cu01-cu01-r18
description: |
  Plan a minimal installation route from confirmed prerequisites and interpret the recorded Screen order without inferring untested dependencies.
---

# Plan Installations from Confirmed Prerequisites

## Purpose
Choose the fewest supported installation steps needed to make every requested output ready.

## When to Use
Use for a supplier-locked installation order, especially when the recorded Screen order is relevant to route selection.

## Inputs / Expected Context
Use `required_output`, `starting_stock`, successful installation receipts, and any applicable prerequisite rules or trace evidence.

## Workflow
1. Work backward from `required_output` to identify the missing requested components and their supported prerequisites. Do not add components merely because they appeared earlier in a trace. Reorder steps only when they are known to be independently legal.
2. Before acting on each proposed step, delegate the readiness check:
   [reuse skill: check-installation-readiness | when: an installation is proposed | provides: a skip, proceed, or withhold decision and a readiness update on confirmed success]
3. Inspect only if the current image state is unclear. Inspection costs a call and reports state, not dependency rules.
4. Submit once every requested output is ready.

## Verification
Use the recorded Screen order to distinguish tested states from unknown prerequisites:

- **Steps 1–2:** Glyph installed with only Runtime ready. Inspection confirmed both outputs and showed Glyph as the only successful operation in this order so far. Whether Glyph requires Runtime was not tested.
- **Step 3:** Raster installed with Runtime and Glyph ready. That combination was sufficient; the trace does not establish that either output was necessary. Installing Raster before Glyph was not tested.
- **Step 4:** Screen returned `missing_processing_prerequisite` and voided the image while Runtime, Glyph, and Raster were ready and work units remained. That set was insufficient under the recorded conditions. The failure does not identify the missing prerequisite or establish which of the three ready outputs Screen needs.

## Constraints / Guardrails
Do not treat the recorded route as a prerequisite list. Use the readiness decision before each installation; if it withholds the step, leave the image unchanged rather than testing an assumption.

## Output
Submit the image when all requested outputs are confirmed ready. The recorded order requested only `screen_ready` and ended during installation, so it provides no evidence of successful submission or of any additional delivery condition.
