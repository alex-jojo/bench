---
name: dependency-r08-r05
description: |
  Generates mapped_rows through dictionary loading, group expansion, and line mapping for reporting deliverables.
---

### Dependency R05: Mapped Rows Generation

**Purpose**  
Produce `mapped_rows` by loading the dictionary, expanding required groups, and mapping lines to fulfill reporting deliverables.

**When to Use**  
When the deliverable requires `mapped_rows` and the worksheet contains the supplier's batch. Use this skill to ensure prerequisites like `dictionary_attached` and group expansions are materialized before mapping.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `account_index`, `dictionary_attached`).  
- No prior expansion of the same group may have been applied by the supplier or during this order.  

**Workflow**  
1. **Load the dictionary** (`load_dictionary`) to attach the account dictionary to the workbook.  
2. **Expand the store group** using `[reuse skill: expand-group-to-materialize-key | when: store group | provides: store_expanded]` to unlock the store's key output.  
3. **Map lines** (`map_lines`) to assign reporting lines to original postings, using the expanded store and attached dictionary.  
4. **Publish** (`publish`) the `mapped_rows` to submit the deliverable.  

**Verification**  
Confirm `mapped_rows` is generated and `store_expanded` is available in `available_outputs` after expansion. If any step fails, the candidate is voided.  

**Constraints / Guardrails**  
- **Single-use**: Reusing `expand-group-to-materialize-key` for the same group voids the candidate.  
- **Prerequisites**: Ensure `dictionary_attached` is available before expansion.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

**Output**  
The `mapped_rows` output, which satisfies the reporting deliverable requirement and enables downstream processing.
