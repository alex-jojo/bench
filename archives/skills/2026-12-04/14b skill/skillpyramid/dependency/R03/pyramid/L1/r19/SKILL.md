---
name: dependency-r03-r19
description: |
  Ensure account index prerequisite is met before publication
---

# Account Index Prerequisite for Publication

## Purpose
Verify that `account_index` is explicitly generated via reusable indexing before attempting publication, resolving delivery rejections caused by missing prerequisites.

## When to Use
When preparing to publish a work order that requires `account_index` as a deliverable, especially after expansions like `account_expanded` are present but indexing has not occurred.

## Inputs / Expected Context
- Worksheet with `account_expanded` in `starting_stock`
- `dictionary_attached` already present (from prior `load_dictionary`)

## Workflow
1. [reuse skill: index-accounts | when: account index needed | provides: account_index]
2. Confirm `account_index` appears in `available_outputs` before executing `publish`.

## Verification
Check that `account_index` is explicitly listed in `available_outputs` after step 1, ensuring publication can proceed without rejection.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present (as required by `index-accounts`)
- Cannot proceed if `index-accounts` fails (would void the candidate)
- Does not handle expansions or dictionary attachment itself

## Output
Valid worksheet state with `account_index` available for publication
