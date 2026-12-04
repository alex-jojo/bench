---
name: dependency-r08-r06
description: |
  Provisional Skill: **Index Accounts, Reuse Dictionary Attachment, Map Lines, Publish**
---

# Index-Accounts-Reuse-Dictionary-Map-Publish

## Purpose  
Index source accounts, ensure dictionary attachment via reuse, map lines to postings, and publish the completed worksheet.

## When to Use  
When `account_index` and `dictionary_attached` are missing from the worksheet, and the deliverable requires `mapped_rows` for publication.

## Inputs / Expected Context  
- `starting_stock` contains `source_rows` but lacks `account_index` and `dictionary_attached`.  
- No prior expansion of account/period/store groups (expansions are irrelevant to this sequence).  

## Workflow  
1. **Apply `index_accounts`** to produce `account_index`, linking source accounts to supplier records.  
2. **Reuse [dictionary-attachment-prerequisite]** to ensure `dictionary_attached` is present via `load_dictionary`.  
3. **Apply `map_lines`** to assign reporting lines to postings, producing `mapped_rows`.  
4. **Publish** the worksheet once `mapped_rows` is available.  

## Verification  
Confirm `mapped_rows` is present after `map_lines` and that `dictionary_attached` was successfully produced via reuse.  

## Constraints / Guardrails  
- `index_accounts` must precede dictionary attachment (no reversal).  
- Expanding groups (store, account, period) is unnecessary and may delay fulfillment.  
- `load_dictionary` is encapsulated in the reused skill; no direct call is needed.  

## Output  
The worksheet with `mapped_rows` produced via `map_lines`, ready for publication.  

## Reuse Reference  
```text  
[reuse skill: dictionary-attachment-prerequisite | when: dictionary_attached missing | provides: dictionary_attached]  
```
