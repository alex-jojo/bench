---
name: group-expansion-and-publication-workflow
description: |
  A concrete implementation of the group expansion and publication pattern, delegating to the abstract skill for reusable structure.
---

# Group Expansion and Publication Workflow

## Purpose
Define a reusable pattern for work orders that require expanding a group (account, period, or store) and publishing the worksheet when prerequisites are met.

## When to Use
Work orders requiring expansion of a group (account, period, or store) to generate a specific output (e.g., account_expanded, period_expanded, store_expanded) that enables publication.

## Inputs / Expected Context
- A worksheet with the base data and starting stock (e.g., base_worksheet, account_index, dictionary).
- A group to be expanded (account, period, or store) that is exposed on the worksheet.
- The required output (e.g., account_expanded, period_expanded, store_expanded) for publication.

## Workflow
[reuse skill: group-expansion-and-publication-pattern | when: expand group and verify output | provides: publication]

## Verification
- The required output (e.g., account_expanded) must be present in `available_outputs` before publication.
- The worksheet must meet the deliverable criteria defined by the required output.

## Constraints / Guardrails
- The group to be expanded must be exposed on the worksheet.
- Expansion must occur before publication to ensure the required output is materialized.
- Single-use processing tools (e.g., `expand_account`) cannot be reapplied once completed.

## Output
Successful publication of the worksheet when the required output from group expansion is present and the deliverable is met.
