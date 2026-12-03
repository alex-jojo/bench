---
name: gate-actions-on-confirmed-inventory
description: |
  Check each proposed work-order action against confirmed inventory before processing or publishing.
---

# Gate Actions on Confirmed Inventory

## Purpose
Prevent repeated processing, missing-input attempts, and premature publication without choosing the work order’s route.

## When to Use
Before each action in a single-use work order and after receiving its receipt.

## Inputs / Expected Context
- `starting_stock` and any subsequent receipts.
- One proposed action. For processing, the caller supplies why it is needed, its named output, and its established inputs. For `publish`, the caller supplies the complete set of acceptance artifacts.
- Remaining calls and work units, when known.

## Workflow
1. Initialize confirmed inventory from `starting_stock`. Whenever a receipt includes `available_outputs`, replace the inventory with that full list, even if it is empty. If the receipt omits the list, retain the last confirmed inventory.
2. For processing, skip the producer if its output is already present. Otherwise, proceed only if the operation is needed, has not already run, all required inputs are known and confirmed present, and a work unit is available. Treat producers of stocked outputs as already run even if they do not appear in `episode_completed_operations`.
3. For `publish`, proceed only when every artifact required for acceptance is in confirmed inventory. Reserve a call for submission; do not use it to test readiness.
4. Issue one action per call. Review its receipt before choosing the next action. Use `inspect` only when inventory or resources need clarification.

## Verification
Before processing, verify that the output is absent and every established input is present. After processing, check the receipt for the named output before relying on it. Before publishing, check the complete acceptance set against the latest confirmed inventory. Confirm acceptance from the publication receipt.

## Constraints / Guardrails
Repeating completed processing or attempting it with a missing input voids the candidate and ends the order. Do not probe uncertain prerequisites with processing. At zero work units, processing has no effect. An `invalid_action_format` receipt costs one call and executes nothing; if the order remains open, continue from the last confirmed inventory. Publication ends the order whether accepted or rejected.

## Output
A decision to proceed with, skip, or hold the proposed action, plus the confirmed inventory to use for the next decision.
