---
name: dependency-r09-r08
description: |
  Sequence of Group Expansions for Source Rows Generation using expand-group
---

# Sequence of Group Expansions for Source Rows Generation

## Purpose
Perform sequential group expansions using the expand-group skill to generate `source_rows` for publication.

## When to Use
When the deliverable requires `source_rows` through sequential expansion of store, period, and account groups via the expand-group skill.

## Inputs / Expected Context
The worksheet must contain `base_worksheet`, `account_index`, and `dictionary_attached` in `starting_stock`.

## Workflow
1. [reuse skill: expand-group | when: expand store group | provides: store_expanded]  
2. [reuse skill: expand-group | when: expand period group | provides: period_expanded]  
3. [reuse skill: expand-group | when: expand account group | provides: account_expanded]  
4. Publish `source_rows` once all expansions are complete.

## Verification
Confirm `source_rows` appears in `available_outputs` after sequential expansions and publication.

## Constraints / Guardrails
- Expansions must occur in **store → period → account** order.  
- Each expansion must target the outermost remaining group.  
- Reuse of `expand-group` is required for each step; direct tool application is invalid.  

## Output
The `source_rows` output, enabling publication of the deliverable.
