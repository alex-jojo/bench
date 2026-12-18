---
name: dependency-r09-r06
description: |
  Assign reporting lines using group expansion and mapping
---

# Mapping Line Assignment with Group Expansion

## Purpose
Assign reporting lines to original postings by first expanding the required group, then mapping lines using account indexing and dictionary attachment.

## When to Use
When the deliverable requires `mapped_rows` and the starting_stock contains `source_rows` but lacks expanded group outputs, account index, or dictionary attachment.

## Inputs / Expected Context
The worksheet must contain the base supplier batch and `source_rows`. No expanded group outputs, `account_index`, or `dictionary_attached` may be present in starting_stock.

## Workflow
1. [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
2. Apply `index_accounts` to build the account index.  
3. Apply `load_dictionary` to attach the account dictionary.  
4. Apply `map_lines` to assign reporting lines.  
5. Apply `publish` to submit the deliverable.

## Verification
Confirm `mapped_rows` is generated after successful group expansion, indexing, and dictionary attachment. Publication must be accepted to validate completion.

## Constraints / Guardrails
- Group expansion must be performed before mapping lines.  
- Skipping prerequisites voids the candidate irreversibly.  
- This skill assumes the `expand-group` skill handles group type specificity.

## Output
The `mapped_rows` output with reporting lines assigned to original postings.
