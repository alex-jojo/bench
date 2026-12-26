---
name: check-installation-readiness
description: |
  Check whether a proposed installation should be skipped, can proceed safely, or must be withheld because prerequisite readiness is uncertain.
---

# Check Installation Readiness

## Purpose
Guard one proposed installation against duplicate installs and unmet prerequisites.

## When to Use
Apply immediately before each proposed installation and update readiness after its receipt.

## Inputs / Expected Context
- The proposed installation and the output it produces.
- `starting_stock` and successful installation receipts for the current image.
- Applicable prerequisite rules or evidence of a successful installation of the same component under matching conditions.

## Workflow
1. Build the ready set from `starting_stock` and outputs confirmed by successful installation receipts.
2. If the proposed output is already ready, skip the installation without making a call.
3. Otherwise, proceed only if the applicable rules or evidence establish that the current state is sufficient for this installation. If sufficiency is uncertain, withhold the installation.
4. Add the named output to the ready set only after a receipt confirms success. A failed, invalid, or no-effect attempt does not add an output.

## Verification
If an `available_outputs` report is already available, use it to cross-check the ready set. It confirms current readiness, not dependency rules.

## Constraints / Guardrails
Never install to test a suspected prerequisite. A duplicate install or an install with an unmet prerequisite voids the image. A successful step shows that its recorded prior state was sufficient; it does not prove that every preceding output was necessary or that omitting or reordering earlier steps is safe.

## Output
A decision for the proposed step: **skip** because the output is ready, **proceed** because the current state is supported as sufficient, or **withhold** because sufficiency is unconfirmed. Update the ready set only on confirmed success.
