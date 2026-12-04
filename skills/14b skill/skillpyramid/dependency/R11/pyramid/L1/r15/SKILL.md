---
name: dependency-r11-r15
description: |
  Prerequisite Validation for Mapping Operations with Account Indexing
---

# Prerequisite Validation for Mapping Operations

## Purpose
Ensure `map_lines` can be executed by verifying `source_rows` availability and generating `account_index` as a prerequisite for downstream operations.

## When to Use
When validating prerequisites for `map_lines` execution and ensuring `account_index` is available for mapping/aggregation workflows.

## Inputs / Expected Context
- `base_worksheet` (supplier batch data)
- `dictionary_attached` (account dictionary file)
- No prior expansions or mappings

## Workflow
1. [reuse skill: apply-index-accounts-tool | when: generating account index | provides: account_index]
2. Confirm `account_index` appears in available outputs
3. Check if `source_rows` are present in available outputs
4. If `source_rows` are missing, validate if they can be generated or if the order must be halted
5. Proceed with `map_lines` only if `source_rows` are confirmed available

## Verification
- Check that `account_index` is present in available outputs
- Confirm `source_rows` availability before invoking `map_lines`
- Ensure no errors or voids occurred during processing

## Constraints / Guardrails
- Requires `dictionary_attached` to be present in starting_stock
- Fails if applied without the supplier batch data
- Cannot be reused if already completed in this worksheet

## Output
- `account_index` (mapping of source accounts to supplier record keys)
- Validation status for `source_rows` prerequisite
