---
name: dependency-r01-r10
description: |
  Provisional Skill: Sequential Processing for Reporting-Line Mapping with Reused Group Expansion
---

### Provisional Skill: Sequential Processing for Reporting-Line Mapping  
**Supported Rules:**  
1. **Group Expansion via Reuse:** Use `[reuse skill: expand-group | when: expand_store | provides: store_expanded]` to expand the store group.  
2. **Dictionary Attachment Required:** `load_dictionary` is necessary to enable `map_lines`, as evidenced by the availability of `dictionary_attached` before mapping.  
3. **Account Expansion via Reuse:** Use `[reuse skill: expand-group | when: expand_account | provides: account_expanded]` to expand the account group before `map_lines`.  
4. **Publish Only After Mapping:** `publish` requires `mapped_rows` as the final output, validated by the accepted publication in the terminal state.  

**Applicability:**  
This sequence applies when the deliverable requires `mapped_rows` and the starting stock includes `base_worksheet`, `period_expanded`, and `account_index`. It assumes no missing prerequisites (e.g., unexpanded groups or unattached dictionaries).  

**Unresolved Cases:**  
- **Alternative Orders:** Could `expand_period` or `expand_store` be reordered without failure? The evidence does not test this.  
- **Skipped Steps:** What if `load_dictionary` is omitted? The trajectory’s success rules this out for the given conditions.  
- **Resource Constraints:** The trajectory uses 5 calls (minimum), but work units (7 → 3) suggest no resource exhaustion, leaving untested scenarios with fewer units.  

**Cited Evidence:**  
Trajectory `R10` (synthetic) demonstrates success with the sequence:  
`[reuse skill: expand-group | when: expand_store | provides: store_expanded]` → `load_dictionary` →  
`[reuse skill: expand-group | when: expand_account | provides: account_expanded]` → `map_lines` → `publish`.  
The terminal state confirms `mapped_rows` meets the target, and publication is accepted.
