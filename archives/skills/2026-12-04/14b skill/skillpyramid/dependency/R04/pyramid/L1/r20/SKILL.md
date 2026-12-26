---
name: dependency-r04-r20
description: |
  Deliver postings with period, store, and account details via group expansion and mapping.
---

# Expand Groups and Process Deliverable

## Purpose
Delegate group expansion to `expand-group-for-output-materialization`, then map lines and aggregate store totals to deliver postings with financial context.

## When to Use
When the worksheet contains the supplier's batch and the deliverable requires `account_expanded`, `period_expanded`, `mapped_rows`, and `store_totals` without further processing steps.

## Inputs / Expected Context
- Supplier's batch (`base_worksheet`) is present.
- Deliverable explicitly requests `account_expanded`, `period_expanded`, `mapped_rows`, and `store_totals`.
- No prerequisites (e.g., `mapped_rows`, `account_index`) are required for expansion.
- Dictionary attachment (`dictionary_attached`) may be present but is not mandatory.

## Workflow
1. [reuse skill: expand-group-for-output-materialization | when: deliverable explicitly targets account/period expansion | provides: `account_expanded`/`period_expanded`]
2. Apply `map_lines` to assign reporting lines, producing `mapped_rows`.
3. Aggregate store totals using `aggregate` on `mapped_rows` to generate `store_totals`.
4. Confirm presence of `account_expanded`, `period_expanded`, `mapped_rows`, and `store_totals` in `available_outputs`.
5. Attempt publication; if failed, verify completeness of `source_rows` and dictionary mappings.

## Verification
- Inspection confirms `account_expanded`, `period_expanded`, `mapped_rows`, and `store_totals` are in `available_outputs`.
- Publication succeeds only when all deliverable requirements (data completeness, dictionary mappings) are satisfied.

## Constraints / Guardrails
- Reuse of `expand-group-for-output-materialization` is void if deliverable requires steps beyond group expansion.
- Supplier's batch (`base_worksheet`) must already be present.
- Dictionary attachment (`dictionary_attached`) is optional but may affect mapping validity.

## Output
Expanded group outputs (`account_expanded`, `period_expanded`), mapped rows (`mapped_rows`), and aggregated store totals (`store_totals`) for the deliverable.
