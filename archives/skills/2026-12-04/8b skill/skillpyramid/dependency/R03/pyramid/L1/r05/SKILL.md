---
name: dependency-r03-r05
description: |
  Mapping Requires Indexing, Period Expansion, and Reused Account Expansion
---

### Provisional Skill: Mapping Requires Indexing, Period Expansion, and Reused Account Expansion

**Supported Rules:**  
To produce the required output `mapped_rows` for reporting-line detail, the following steps must be executed in sequence:  
1. **[reuse skill: expand-account | when: account_expanded missing | provides: account_expanded]**  
   Reuse the `expand-account` skill to ensure `account_expanded` is available for indexing.  
2. **Index Accounts** (`index_accounts`) to create `account_index`, linking source accounts to supplier records.  
3. **Expand Period** (`expand_period`) to generate `period_expanded`, ensuring period-level grouping is available.  
4. **Map Lines** (`map_lines`) using the indexed accounts and expanded period to assign reporting lines to source postings.  
5. **Publish** (`publish`) once `mapped_rows` is achieved.  

**Applicability:**  
This sequence is valid when the target deliverable is `mapped_rows`, and the starting_stock lacks `account_index`, `period_expanded`, or `account_expanded`. The evidence confirms that skipping `index_accounts`, `expand_period`, or `expand_account` would void the candidate (as per the irreversible failure rule), making these steps necessary in this context.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** If `account_expanded` or `period_expanded` were already present in starting_stock, this sequence might be shortened. However, this instance explicitly requires their creation.  
- **Order Flexibility:** While the trajectory orders `expand_account` before `index_accounts`, other valid sequences (e.g., expanding store first) might exist if the target required different grouping keys.  

**Cited Evidence:**  
- Trajectory `R05` demonstrates that `expand_account`, `index_accounts`, and `expand_period` are prerequisites for `map_lines`, as their outputs (`account_expanded`, `account_index`, `period_expanded`) are listed as newly completed required outputs.  
- The terminal outcome confirms that skipping these steps would result in an irreversible failure, as the required outputs would remain unmet.  

**Note:** This skill applies to this instance but does not establish a universal rule. Other workflows may vary based on starting_stock and target requirements.
