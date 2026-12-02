---
name: dependency-r01-r07
description: |
  Provisional Skill: **Store Totals Publication Sequence with Reuse**
---

### Provisional Skill: **Store Totals Publication Sequence with Reuse**

**Supported Rules:**  
1. **Dependency Chain for `store_totals`:**  
   - `load_dictionary` must precede `map_lines`, which must precede `aggregate`, which must precede `publish`.  
   - This sequence ensures the dictionary is attached, lines are mapped, and aggregation can occur before final submission.  

2. **Prerequisite Validation:**  
   - If `dictionary_attached` is missing, `map_lines` and `aggregate` cannot proceed.  
   - If `mapped_rows` is absent, `aggregate` fails to produce `store_totals`.  

**Applicability:**  
This sequence applies when the required output is `store_totals`, and the starting stock includes `account_index`, `source_rows`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`).  

**Unresolved Cases:**  
- **Alternative Orderings:** Could `expand_*` tools (e.g., `expand_store`) be interleaved without disrupting the chain? The trajectory does not test this.  
- **Missing Prerequisites:** If `account_index` is absent, `map_lines` might fail, but this scenario is not observed here.  

**Citations:**  
- **Trajectory R07** confirms the sequence `load_dictionary → map_lines → aggregate → publish` achieves `store_totals` with 4 calls.  
- Observations rule out skipping `load_dictionary` or `map_lines` (e.g., `aggregate` fails without `mapped_rows`).  

**Note:** This example does not establish universal rules; other workflows may vary based on starting stock or tool availability.

**Workflow Adjustments:**  
- **Reused Operation:** The `expand_store` step is replaced with a reuse of `[reuse skill: expand-group-publish | when: store expansion required | provides: store_expanded]`.  
- **Publish Integration:** The `publish` step now leverages the atomic `expand-group-publish` skill's built-in publication, ensuring consistency with shared deliverables.  

**Rewritten Workflow:**  
1. **Load Dictionary**: Attach the account dictionary to the workbook.  
2. **Map Lines**: Assign reporting lines to original postings using the `account_index`.  
3. **Aggregate**: Compute totals for the store using `store_expanded` (derived via `expand-group-publish`).  
4. **Publish**: Finalize the worksheet with `publication_accepted: true`.  

**Verification:**  
- Confirm `store_expanded` is available in `available_outputs`.  
- Validate `publication_accepted: true` and `task_success: true`.  

**Constraints / Guardrails:**  
- **Reusability**: Only use `expand-group-publish` for group expansion; no direct `expand_store` calls.  
- **Prerequisite Check**: Ensure `dictionary_attached` and `mapped_rows` exist before `aggregate`.  
- **No Redundancy**: Avoid duplicate `publish` steps by relying on `expand-group-publish`'s built-in publication.
