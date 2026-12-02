

**Skill: Systematic Expansion and Validation for Required Output**  
**Applicable Rules:**  
1. **Expand Groups in Order:** Expand `period_expanded`, `store_expanded`, and `account_expanded` sequentially if the target requires materialization of period, store, or account keys.  
2. **Load Dictionary When Needed:** Use `load_dictionary` if the target requires a dictionary attachment (e.g., for `dictionary_attached`).  
3. **Map Lines for Reporting:** Apply `map_lines` if the target demands assigned reporting lines (e.g., `mapped_rows`).  
4. **Aggregate for Totals:** Use `aggregate` to generate `store_totals` when required.  
5. **Validate Prerequisites:** Only apply a tool if its prerequisites (e.g., `period_expanded` for `store_totals`) are already available.  
6. **Publish on Success:** Submit the worksheet for publication once the required output is generated and no further processing is needed.  

**Unresolved Cases:**  
- **R11/R12:** Failed due to premature tool application (e.g., `expand_store` without `period_expanded` or `load_dictionary`).  
- **R13/R14:** Attempted `expand_account` before `period_expanded` was available, leading to invalid operations.  

**Key Observations:**  
- **Success Cases (R01, R03, R05, R07):** Followed correct expansion order and validated prerequisites.  
- **Failure Cases (R11, R12):** Applied tools out of sequence or without required inputs, voiding the candidate.  

**Action Plan:**  
1. **Inspect** to confirm available outputs and remaining resources.  
2. **Expand** groups (period, store, account) in order of dependency.  
3. **Load dictionary** if required for mapping or aggregation.  
4. **Map lines** or **aggregate** as needed for final output.  
5. **Publish** only when the required output is fully materialized.  

**Skill Output:**  
This skill ensures minimal calls by prioritizing prerequisite checks, sequential expansion, and tool reuse, avoiding invalid operations that void the candidate. Resolved cases follow the correct order, while unresolved cases highlight the need for strict prerequisite validation.