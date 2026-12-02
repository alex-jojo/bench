---
name: group-expansion-and-publication-pattern
description: |
  A high-level abstract skill defining the common structure of work orders requiring group expansion and publication.
---

# Group Expansion and Publication Pattern

## Purpose
Define a reusable pattern for work orders that require expanding a group (account, period, or store), materializing its output, and publishing the worksheet when prerequisites are met.

## When to Use
Work orders requiring expansion of a group (account, period, or store) to generate a specific output (e.g., account_expanded, period_expanded, store_expanded) that enables publication.

## Inputs / Expected Context
- A worksheet with the base data and starting stock (e.g., base_worksheet, account_index, dictionary).
- A group to be expanded (account, period, or store) that is exposed on the worksheet.
- The required output (e.g., account_expanded, period_expanded, store_expanded) for publication.

## Workflow
1. **Expand the group**: Apply `expand_account`, `expand_period`, or `expand_store` to materialize the required output (e.g., account_expanded).
2. **Verify output**: Confirm the expanded output is present in `available_outputs` before proceeding.
3. **Publish**: Submit the worksheet for publication once the required output is available.

## Verification
- The required output (e.g., account_expanded) must be present in `available_outputs` before publication.
- The worksheet must meet the deliverable criteria defined by the required output.

## Constraints / Guardrails
- The group to be expanded must be exposed on the worksheet.
- Expansion must occur before publication to ensure the required output is materialized.
- Single-use processing tools (e.g., `expand_account`) cannot be reapplied once completed.

## Output
Successful publication of the worksheet when the required output from group expansion is present and the deliverable is met.
