---
name: dependency-r05-r01
description: |
  Provision the `account_expanded` output for publication after attaching the account dictionary, ensuring dictionary linkage is available for downstream operations.
---

# Dependency R05 R01: Account Expansion for Publication

## Purpose
Provision the `account_expanded` output for publication after attaching the account dictionary, ensuring dictionary linkage is available for downstream operations.

## When to Use
When the worksheet requires `account_expanded` as the deliverable and `dictionary_attached` is needed as a prerequisite. This operation must precede `expand_account` to ensure dictionary linkage is available.

## Inputs / Expected Context
- `base_worksheet` from starting_stock
- `dictionary_attached` from `load-dictionary` (via reuse)
- `account_expanded` from `expand_account` (when applicable)

## Workflow
1. [reuse skill: load-dictionary | when: dictionary_attached needed | provides: dictionary linkage]
2. Call `expand_account` to produce `account_expanded`
3. Optional: Call `inspect` to verify `account_expanded` in `available_outputs`
4. Call `publish` to submit the worksheet for delivery

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after `load-dictionary` execution. Verify `account_expanded` is present before publication. Failure to produce these outputs voids the candidate.

## Constraints / Guardrails
- Mandatory prerequisite: `load-dictionary` must precede `expand_account` and `publish` when dictionary linkage is required
- Single-use operations: Cannot reapply `load-dictionary` or `expand_account` once performed
- Tool-specific: Only produces `account_expanded` and relies on `dictionary_attached` for linkage

## Output
`account_expanded` - Expanded account group enabling publication when dictionary linkage is available
