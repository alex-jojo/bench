---
name: dependency-r11-r17
description: |
  Map original postings to reporting lines using shared group expansion and line mapping
---

# Dependency-R11-R17: Mapping Original Postings to Reporting Lines

## Purpose
Map original postings to reporting lines by reusing shared group expansion and applying line mapping rules.

## When to Use
When the target deliverable requires `mapped_rows` and the worksheet contains `source_rows`, `dictionary_attached`, and the necessary group expansion outputs.

## Inputs / Expected Context
- `source_rows` (supplied in `starting_stock`)
- `dictionary_attached` (from `load_dictionary`)
- `account_expanded` (from `direct-group-expansion` for account groups)
- No prerequisites for `aggregate` or `index_accounts` unless explicitly required

## Workflow
1. **Expand Account Group**:  
   [reuse skill: direct-group-expansion | when: expanding account group | provides: account_expanded]  
   Expand the account group to produce `account_expanded` output.

2. **Build Account Index**:  
   Use `index_accounts` to create `account_index` linking supplier records to reporting lines.

3. **Map Lines**:  
   Apply `map_lines` to assign reporting lines to source accounts using `account_index` and `dictionary_attached`.

4. **Verify Output**:  
   Confirm `mapped_rows` is generated and matches the deliverable requirements.

## Verification
- Check that `mapped_rows` is produced without unintended aggregation (`store_totals`) or missing prerequisites.
- Ensure `direct-group-expansion` is used for account group expansion before line mapping.

## Constraints / Guardrails
- **No Direct Aggregation**: Avoid using `aggregate` as it produces `store_totals` incompatible with `mapped_rows`.
- **Group-Specific Expansion**: Only use `direct-group-expansion` for account groups; other group expansions are handled separately.
- **Dependency Order**: `direct-group-expansion` must precede `index_accounts` and `map_lines` in the workflow.

## Output
`mapped_rows` containing original postings mapped to reporting lines, ready for publication.
