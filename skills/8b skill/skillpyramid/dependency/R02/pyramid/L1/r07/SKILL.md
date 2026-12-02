---
name: dependency-r02-r07
description: |
  Generate store totals by expanding the store group and aggregating the results.
---

# Generate Store Totals

## Purpose
Produce `store_totals` by expanding the store group and aggregating the mapped data.

## When to Use
- The deliverable explicitly requires `store_totals`.
- The worksheet contains the base batch (`starting_stock`).
- The `store_expanded` group is available or can be generated via expansion.

## Inputs / Expected Context
- A worksheet containing the supplier's base batch (`starting_stock`).
- A specified group type (store) to expand.
- Sufficient work units to execute the `expand_store` tool, `aggregate`, and `publish`.

## Workflow
1. [reuse skill: expand-group-to-expanded-output | when: store_expanded needed | provides: store_expanded]
2. Execute `aggregate` to calculate totals for the expanded store data.
3. Call `publish` to submit the worksheet as the deliverable.

## Verification
- Confirm `store_expanded` is present after expansion.
- Ensure `aggregate` and `publish` complete without voiding the candidate.

## Constraints / Guardrails
- **Single Group Expansion**: Only the store group is expanded here.
- **Preprocessing Assumption**: Assumes `store_expanded` is available or can be generated.
- **Irreversible Failure**: Missing prerequisites (e.g., `store_expanded`) voids the candidate.

## Output
The worksheet containing `store_totals` and the deliverable published as-is.
