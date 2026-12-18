---
name: dependency-r12-r20
description: |
  Expand period and store groups, ensuring dictionary attachment before mapping to generate source_rows for publication.
---

# Expand Groups and Map Lines

## Purpose
Expand period and store groups, ensuring the account dictionary is attached before mapping to generate source_rows required for publication.

## When to Use
When preparing the worksheet for mapping operations that require grouped data and dictionary attachment, such as generating source_rows for publication.

## Inputs / Expected Context
- Base worksheet with `account_index` and `starting_stock` containing necessary data.
- No existing `dictionary_attached` output.
- `expand_store` and `expand_period` operations may need to be performed if groups are closed.

## Workflow
1. [reuse skill: load-dictionary | when: dictionary attachment required | provides: dictionary_attached]
2. If groups are closed, call `expand_store` to open the store group.
3. Call `expand_period` to open the period group.
4. Execute `map_lines` to generate `mapped_rows` and ensure `source_rows` is explicitly available.
5. Verify `source_rows` exists in `available_outputs` via `inspect`.
6. Proceed to `aggregate` or `publish` as needed.

## Verification
Confirm `dictionary_attached` appears in `available_outputs` after step 1. Ensure `source_rows` is listed in `available_outputs` before attempting publication.

## Constraints / Guardrails
- Requires `account_index` to be present in `starting_stock` or `available_outputs`.
- Cannot proceed if `dictionary_attached` already exists.
- Failure to meet prerequisites voids the candidate irreversibly.
- `expand_store`/`expand_period` must be called if groups are closed.

## Output
`source_rows` and `dictionary_attached` outputs, confirming grouped data and dictionary readiness for subsequent operations.
