---
name: dependency-r09-r10
description: |
  Mapping Requires Prerequisite Expansions and Dictionary Attachment
---

### Provisional Skill: Mapping Requires Prerequisite Expansions and Dictionary Attachment

**Purpose**  
Produce `mapped_rows` by ensuring required group expansions and dictionary attachment are completed before mapping.

**When to Use**  
When the deliverable requires `mapped_rows` and the worksheet includes `store_expanded` and `account_index` as starting stock. This skill handles the sequence of expansions and dictionary attachment needed for mapping.

**Inputs / Expected Context**  
- Worksheet with `store_expanded` and `account_index` as starting stock  
- Available tools: `expand-group`, `load_dictionary`, `map_lines`  
- Required outputs: `period_expanded`, `account_expanded`, `dictionary_attached`  

**Workflow**  
1. [reuse skill: expand-group | when: expand period group | provides: period_expanded]  
2. [reuse skill: load_dictionary | when: attach account dictionary | provides: dictionary_attached]  
3. [reuse skill: expand-group | when: expand account group | provides: account_expanded]  
4. [reuse skill: map_lines | when: assign reporting lines | provides: mapped_rows]  
5. [reuse skill: publish | when: worksheet meets deliverable | provides: publication_accepted]  

**Verification**  
Confirm `mapped_rows` is produced and `publication_accepted` status is achieved through `inspect` after mapping.  

**Constraints / Guardrails**  
- Requires `store_expanded` and `account_index` as starting stock  
- Only valid for deliverables needing `mapped_rows`  
- Fails if any prerequisite (expansion/dictionary) is missing  

**Output**  
`mapped_rows` with reporting lines assigned to original postings, validated through publication.
