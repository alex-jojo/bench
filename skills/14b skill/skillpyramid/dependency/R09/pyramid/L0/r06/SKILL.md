---
name: dependency-r09-r06
description: |
  Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**
---

### Provisional Skill: **Index, Load, Map, Publish for Reporting-Line Detail**

**Supported Rules:**  
- To deliver `mapped_rows` (required output), **`index_accounts`** must first create an `account_index`, followed by **`load_dictionary`** to attach the account dictionary, then **`map_lines`** to assign reporting lines. This sequence was confirmed in trajectory **R06** (steps 1–3), which achieved `mapped_rows` with 3 processing calls and succeeded on publication (step 4).  
- **`publish`** is valid once `mapped_rows` is available, as demonstrated by the accepted submission in R06.  

**Applicability:**  
- This sequence applies when the starting_stock includes `source_rows` and expansions (`account_expanded`, `period_expanded`, `store_expanded`) are already present (as in R06). No expansion steps were needed here.  

**Unresolved Cases:**  
- **Untested possibilities:** Whether expansions (e.g., `expand_account`) are required if starting_stock lacks them.  
- **Evidence rules out:** Aggregation (`aggregate`) or dictionary attachment (`load_dictionary`) being prerequisites for `map_lines` in this context, as R06 succeeded without them.  

**Alternative Explanations Preserved:**  
- Other workflows might require expansions or different ordering if starting_stock is incomplete. This rule is provisional and context-dependent.
