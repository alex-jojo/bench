---
name: dependency-r09-r09
description: |
  Create account index by expanding account group and applying indexing
---

# Account Index Creation via Expansion and Indexing

## Purpose
Create an account index by first expanding the account group and then applying the indexing operation.

## When to Use
When the deliverable requires generating an `account_index` from the base supplier batch.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and any necessary prerequisites for the group expansion.

## Workflow
1. [reuse skill: expand-group | when: account | provides: account_expanded] to expand the account group.
2. Apply `index_accounts` on the base worksheet using the expanded account data.
3. Publish the resulting `account_index` when the worksheet meets the deliverable requirements.

## Verification
Check that `account_expanded` appears in `available_outputs` after expansion, and confirm `account_index` is produced by `index_accounts`.

## Constraints / Guardrails
- The account group must be the outermost remaining group.
- The `expand-group` skill must be used for account expansion.
- This operation is single-use and voids the candidate if reapplied.

## Output
The `account_index` as required by the deliverable.
