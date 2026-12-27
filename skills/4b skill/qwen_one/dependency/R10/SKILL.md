

**Skill: Sequential Group Expansion and Indexing for Required Outputs**  
**Applicability:**  
- **Expand Groups in Order:** Always expand `store`, then `period`, then `account` when required outputs depend on hierarchical grouping.  
- **Load Dictionary First:** If `dictionary_attached` is part of the starting stock, load it before `index_accounts` or `map_lines`.  
- **Index Before Mapping/Aggregation:** Use `index_accounts` to link source accounts to supplier keys before `map_lines` or `aggregate`.  
- **Publish Only When Ready:** Finalize with `publish` only after all required outputs (e.g., `store_expanded`, `account_index`, `mapped_rows`) are achieved.  

**Rules:**  
1. **Inspect First:** Begin with `inspect` to confirm available outputs and remaining resources.  
2. **Expand Groups Sequentially:** For required outputs like `store_expanded`, expand `store` first; for `period_expanded`, expand `period` after `store`.  
3. **Load Dictionary if Needed:** If `dictionary_attached` is missing, load it before `index_accounts` or `map_lines`.  
4. **Index Before Mapping/Aggregation:** Use `index_accounts` to enable `map_lines` or `aggregate` for totals.  
5. **Aggregate for Totals:** Apply `aggregate` only after `map_lines` and `index_accounts` for outputs like `store_totals`.  

**Unresolved Cases:**  
- **Order Conflicts:** Trajectories like R11 failed because `expand_period` was attempted without first loading `dictionary_attached`.  
- **Missing Prerequisites:** R12 failed due to `index_accounts` being applied without expanding `period` or `store`.  
- **Redundant Steps:** Some cases (e.g., R04) directly used `index_accounts` without expanding groups, which is valid if the starting stock includes `dictionary_attached`.  

**Examples:**  
- **R03 (Account Handoff):** Expanded `store` → `period` → `account`, then published.  
- **R07 (Store Totals):** Indexed accounts, mapped lines, then aggregated.  
- **R10 (Reporting-Line Detail):** Expanded `store` → `period` → `account`, indexed, mapped, then published.  

**Key Insight:**  
Success requires adhering to tool dependencies and prerequisite order. Failed trajectories often omitted critical steps (e.g., loading the dictionary) or applied tools out of sequence. The skill emphasizes systematic expansion, indexing, and validation before finalizing with `publish`.