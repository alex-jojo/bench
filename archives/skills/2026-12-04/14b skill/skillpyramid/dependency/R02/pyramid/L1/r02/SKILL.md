---
name: dependency-r02-r02
description: |
  Provisional Skill for Store Handoff Tasks with Reused Indexing
---

### Provisional Skill for Store Handoff Tasks with Reused Indexing

**Supported Rule:**  
To achieve the required deliverable of `store_expanded`, the `expand_store` tool **must be applied**. This is confirmed by trajectory **R02**, where `expand_store` was executed, producing `store_expanded` in the available outputs, which enabled successful publication.

**Applicability:**  
- **Required Output:** When the target is `store_expanded`, prioritize `expand_store` as the critical step.  
- **Prerequisites:** Ensure no prior `expand_store` operation exists (to avoid voiding the candidate).  
- **Resource Constraints:** Use `expand_store` before work units deplete (trajectory R02 used 5/7 work units post-expansion).

**Unresolved Cases:**  
- **Optional Steps:** The trajectory included an unnecessary `expand_period` step. While it did not hinder success, it is **not required** for `store_expanded` (trajectory R02 succeeded without it).  
- **Alternative Paths:** Could `load_dictionary` or `index_accounts` influence `store_expanded`? Unconfirmed; trajectory R02 did not test this.  

**Evidence Summary:**  
- **Confirmed:** `expand_store` → `store_expanded` (trajectory R02, step 3).  
- **Ruled Out:** `expand_period` is not required for `store_expanded` (trajectory R02 succeeded without it).  
- **Untested:** Whether other tools (e.g., `load_dictionary`) could enable shortcuts or dependencies for `store_expanded`.  

**Workflow**  
1. Reuse [reuse skill: index-accounts-map-lines | when: mapped_rows required | provides: account index and reporting lines]  
2. Apply `expand_store` to produce `store_expanded`  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` after `expand_store` completes.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` and `source_rows` to be present (via reused indexing)  
- Cannot be applied if `store_expanded` already exists  
- Avoid redundant expansions unless the work order explicitly demands them  

**Output**  
`store_expanded` with reporting lines assigned to source postings
