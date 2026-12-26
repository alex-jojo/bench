---
name: dependency-r04-r08
description: |
  Provisional Skill: Expansion Sequence for Publication (Revised)
---

# Expansion Sequence for Publication

## Purpose
Materialize `source_rows` by sequentially expanding store, account, and period groups using the reusable expansion pattern.

## When to Use
When the deliverable requires `source_rows` with period, store, and account details, and the worksheet contains the supplier's batch but lacks pre-expanded groups.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present.
- Deliverable explicitly requires `source_rows` with period, store, and account details.
- No prior expansions (`store_expanded`, `account_expanded`, `period_expanded`) are available.

## Workflow
1. [reuse skill: expand-group-for-output-materialization | when: deliverable requires store_expanded | provides: store_expanded]
2. [reuse skill: expand-group-for-output-materialization | when: deliverable requires account_expanded | provides: account_expanded]
3. [reuse skill: expand-group-for-output-materialization | when: deliverable requires period_expanded | provides: period_expanded]
4. Confirm all three group-expanded outputs are available in `available_outputs`.
5. Proceed to publication using the populated `source_rows`.

## Verification
- Inspection confirms presence of `store_expanded`, `account_expanded`, and `period_expanded` in `available_outputs`.
- `source_rows` are populated and ready for publication.

## Constraints / Guardrails
- Requires supplier's batch (`base_worksheet`) to be present.
- Fails if any group expansion voids the worksheet (e.g., missing prerequisites).
- Not applicable if deliverable requires mapping or aggregation beyond group expansion.

## Output
`source_rows` populated with period, store, and account details via sequential group expansion.
