---
name: dependency-r10-r09
description: |
  Attach dictionary and expand a single group via reusable operations
---

### Provisional Skill: Dictionary Attachment with Group Expansion

**Purpose**  
Attach the account dictionary and expand a single group (store, period, or account) to produce the corresponding expanded output. This skill combines dictionary attachment with direct group expansion using the shared `expand-group` capability.

**When to Use**  
- When the deliverable requires both `dictionary_attached` and one of the expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`).  
- When no additional grouping or mapping operations are needed.  

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions (e.g., `dictionary_attached` for account expansion).  
- The target output must be one of the expanded group outputs.  

**Workflow**  
1. Apply the `load_dictionary` tool to attach the dictionary.  
2. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
3. Verify both `dictionary_attached` and the expanded group output are available in `available_outputs`.  
4. Publish the worksheet once both deliverables are satisfied.  

**Verification**  
- Confirm `dictionary_attached` and the expanded group output (e.g., `store_expanded`) are present in `available_outputs`.  
- Ensure publication succeeds after both required outputs are available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required outputs are already present.  
- Requires the group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- Both `dictionary_attached` and the expanded group output (`store_expanded`, `period_expanded`, or `account_expanded`) directly satisfy the deliverable.
