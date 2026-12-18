---
name: dependency-r01-r08
description: |
  Expand required groups before publishing source_rows
---

# Expand Key Groups Before Publication

## Purpose
Expand period, store, and account groups sequentially to unlock source_rows output.

## When to Use
When the deliverable is source_rows and starting_stock includes account_index/dictionary_attached.

## Inputs / Expected Context
- starting_stock contains account_index and dictionary_attached
- available_outputs lacks period_expanded/store_expanded/account_expanded

## Workflow
1. [reuse skill: expand-group | when: expand period group | provides: period_expanded]
2. [reuse skill: expand-group | when: expand store group | provides: store_expanded]
3. [reuse skill: expand-group | when: expand account group | provides: account_expanded]
4. Inspect available_outputs to confirm all expansions succeeded
5. Publish when source_rows appears in available_outputs

## Verification
Confirm period_expanded, store_expanded, and account_expanded appear in available_outputs before publication.

## Constraints / Guardrails
- Must expand all three groups in sequence
- Cannot skip any expansion step
- Each expansion requires separate call to expand-group

## Output
source_rows available for publication after successful group expansions
