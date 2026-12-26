---
name: dependency-r04-r13
description: |
  Expand Store Groups Before Period Groups (with reuse)
---

# Expand Store Groups Before Period Groups

## Purpose
Ensure store group expansion is completed before attempting period group expansion when the deliverable explicitly targets `period_expanded`.

## When to Use
When the required output is `period_expanded` and the worksheet contains the supplier's batch, but `store_expanded` must be present first to avoid voiding the candidate.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present in the worksheet
- Deliverable explicitly targets `period_expanded`
- `store_expanded` must be available in `available_outputs` before proceeding

## Workflow
1. [reuse skill: expand-group-for-output-materialization | when: deliverable targets specific group output | provides: direct group expansion]
2. If deliverable targets `period_expanded`, first confirm `store_expanded` is available in `available_outputs`
3. Verify `period_expanded` appears in `available_outputs` after the shared skill completes expansion

## Verification
- Inspection confirms `store_expanded` is present before the shared skill is applied
- `period_expanded` appears in `available_outputs` after successful expansion via the shared skill

## Constraints / Guardrails
- `expand_period` must never be applied without first having `store_expanded` available
- This rule overrides the shared skill's general "no prerequisites" constraint for `period_expanded` deliverables
- The shared skill's workflow is used only after confirming store expansion is complete

## Output
`period_expanded` generated via the shared skill's expansion workflow after ensuring `store_expanded` is available
