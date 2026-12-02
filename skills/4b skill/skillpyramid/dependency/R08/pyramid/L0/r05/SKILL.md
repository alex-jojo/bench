---
name: dependency-r08-r05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that loading the account dictionary (`load_dictionary`), expanding the store group (`expand_store`), mapping lines (`map_lines`), and publishing (`publish`) in sequence reliably produces the required `mapped_rows` output for "Reporting-line detail" tasks. This sequence avoids unnecessary steps (e.g., `aggregate`, `index_accounts`) and leverages pre-existing outputs like `account_expanded` and `period_expanded`.  

**Observed Rules:**  
1. **Dictionary Attachment is Required:** The `load_dictionary` tool must be called first to attach the account dictionary, as its absence would prevent mapping (e.g., `dictionary_attached` is a prerequisite for `map_lines`).  
2. **Store Expansion Enables Source Rows:** `expand_store` is necessary to expose `source_rows`, which are required for mapping.  
3. **Publish After Completion:** The worksheet must be published (`publish`) once `mapped_rows` is generated to finalize the deliverable.  

**Untested Possibility:**  
Could `map_lines` function without `source_rows`? The trajectory assumes `source_rows` are available via `expand_store`, but no evidence rules out alternative mechanisms (e.g., direct sourcing from `base_worksheet`).  

**Evidence-Ruled-Out Case:**  
Using `aggregate` or `index_accounts` is unnecessary here, as the task depends on mapping original postings, not grouping totals or indexing accounts.  

**Alternative Explanation:**  
The success might depend on the pre-existing state of `account_expanded` and `period_expanded`, which could be context-specific to this work order. Other trajectories might require different tools or orderings.
