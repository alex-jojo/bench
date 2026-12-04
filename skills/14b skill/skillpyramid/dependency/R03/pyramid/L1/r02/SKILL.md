---
name: dependency-r03-r02
description: |
  Expand Account Group for Account Code Materialization with Reuse
---

# Expand Account Group for Account Code Materialization

## Purpose
Provide a reusable atomic capability to expand account groups to materialize original source account codes, with explicit reuse of the shared account indexing capability.

## When to Use
When the deliverable explicitly requires `account_expanded` as the target output, and `dictionary_attached` is already present (from prior `load_dictionary`).

## Inputs / Expected Context
- Base worksheet with exposed account groups
- `dictionary_attached` already present (from prior `load_dictionary`)
- Optional: `account_index` generated via [reuse skill: index-accounts | when: account index generation needed | provides: account_index]

## Workflow
1. [reuse skill: index-accounts | when: account index generation needed | provides: account_index] (if `account_index` is required as a prerequisite)
2. Apply the `expand_account` tool to the worksheet.
3. Confirm `account_expanded` appears in `available_outputs`.

## Verification
Check that `account_expanded` is explicitly listed in `available_outputs` after execution.

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in the worksheet.
- Cannot be used if `dictionary_attached` is missing (would void the candidate).
- `index-accounts` reuse is optional and only needed if `account_index` is required as a prerequisite.

## Output
`account_expanded` (materialized original source account codes)
