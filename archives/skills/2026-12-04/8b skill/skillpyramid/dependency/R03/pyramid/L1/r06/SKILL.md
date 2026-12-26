---
name: dependency-r03-r06
description: |
  Provisional Skill: "Mapping Workflow for Reporting Lines with Account Expansion"
---

# Provisional Skill: "Mapping Workflow for Reporting Lines with Account Expansion"

## Purpose
Provisional Skill: "Mapping Workflow for Reporting Lines with Account Expansion"

## When to Use
Use this operation when the worksheet requires mapping original postings to reporting lines, assuming the account group is expanded and the dictionary is attached.

## Inputs / Expected Context
- The worksheet must contain the supplier's batch as the base input.
- The `account_expanded` output must not already be present in `available_outputs`.
- The account dictionary must be attached to the worksheet via `load_dictionary`.

## Workflow
1. [reuse skill: expand-account | when: account group needs expansion | provides: account_expanded]
2. [reuse skill: map-lines | when: mapping required | provides: mapped_rows]
3. Publish the `mapped_rows` output using `publish`.

## Verification
Check that `account_expanded` is present in `available_outputs` after step 1, and confirm `mapped_rows` is generated before publication.

## Constraints / Guardrails
- This operation is single-use. Reapplying tools voids the candidate.
- Ensure `account_expanded` is not already present before invoking step 1.
- The sequence assumes the dictionary is already attached; if not, `load_dictionary` must precede step 1.

## Output
The `mapped_rows` output, which maps original postings to reporting lines for delivery.
