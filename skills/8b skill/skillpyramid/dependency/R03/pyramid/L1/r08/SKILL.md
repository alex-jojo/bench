---
name: dependency-r03-r08
description: |
  Expand store, period, and account groups to unlock source_rows publication
---

# Expand Groups for Source Rows Publication

## Purpose
Expose hierarchical groups (store, period, account) to enable source_rows availability for publication.

## When to Use
Use this operation when the deliverable requires source_rows and the worksheet contains account_index and dictionary_attached.

## Inputs / Expected Context
- Starting_stock includes account_index and dictionary_attached
- No existing account_expanded, period_expanded, or store_expanded outputs

## Workflow
1. [reuse skill: expand-account | when: expand account group | provides: account_expanded]
2. Apply the expand_period tool to the worksheet.
3. Apply the expand_store tool to the worksheet.
4. Verify that `source_rows` is now available in `available_outputs`.
5. Use `publish` to submit the deliverable.

## Verification
Confirm `source_rows` appears in `available_outputs` after expansions and that `publish` completes successfully.

## Constraints / Guardrails
- Single-use operations: Reapplying any expansion tool voids the candidate
- Precondition: Ensure account_expanded, period_expanded, and store_expanded are not already present
- Failure mode: Missing expansions prevent source_rows availability

## Output
The `source_rows` output, ready for publication as the requested deliverable
