---
name: dependency-r08-r17
description: |
  Provisional Skill: Dictionary Attachment and Mapping Lines for Reporting-Line Assignment
---

### Provisional Skill: Dictionary Attachment and Mapping Lines for Reporting-Line Assignment

**Purpose**  
Attach the account dictionary and assign reporting lines to original postings, producing the required `mapped_rows` deliverable.

**When to Use**  
When the deliverable requires `mapped_rows` and the worksheet contains `source_rows`, `account_index`, and `dictionary_attached` (via `load_dictionary`).

**Inputs / Expected Context**  
- `source_rows` from the supplier's batch.  
- `account_index` for linking accounts to keys.  
- `dictionary_attached` to enable mapping.  
- No prior expansion of the same group (e.g., `period`, `account`, `store`) by the supplier or during this order.  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: group expansion needed | provides: expanded group key]  
2. Load the account dictionary (`load_dictionary`) to attach it to the workbook.  
3. Map lines (`map_lines`) to assign reporting lines to original postings, producing `mapped_rows`.  
4. Verify `mapped_rows` is available in `available_outputs` before proceeding to publication.  

**Verification**  
Confirm `mapped_rows` is present in `available_outputs` and matches the expected structure. If the operation fails, the candidate is voided, and the order must be re-evaluated.  

**Constraints / Guardrails**  
- **Single-use**: Applying this operation again on the same group voids the candidate.  
- **Prerequisites**: Ensure `account_index` and `dictionary_attached` are available before mapping.  
- **Irreversibility**: Failed expansions (e.g., due to missing prerequisites) permanently void the candidate.  

**Output**  
The `mapped_rows` deliverable, enabling downstream steps like aggregation or publication.
