

### Reusable Skill for Ledger Work Orders

**Rule:**  
To complete a work order, **identify the required output** (e.g., `period_expanded`, `account_expanded`, `store_totals`, etc.) and **execute the minimal sequence of operations** to generate it, respecting prerequisites and avoiding redundant steps.  

---

#### **Key Dependencies**  
1. **Expansion Operations**  
   - Use `expand_period`, `expand_account`, or `expand_store` to generate the required output (e.g., `period_expanded`, `account_expanded`, `store_expanded`).  
   - Example: For `store_expanded`, execute `expand_store`.  

2. **Prerequisites**  
   - **`map_lines`** requires:  
     - `dictionary_attached` (via `load_dictionary`).  
     - `account_expanded` and `period_expanded` (via `expand_account` and `expand_period`).  
   - **`aggregate`** requires:  
     - `mapped_rows` (via `map_lines`).  
     - `dictionary_attached` and `source_rows` (via `expand_store`).  

3. **Order of Operations**  
   - Always perform expansions (`expand_...`) before mapping or aggregation.  
   - Load dictionaries (`load_dictionary`) before `map_lines`.  
   - Use `inspect` to verify available outputs and avoid redundant steps.  

---

#### **Applicability**  
- **Success Cases:**  
  - **R01–R10:** Directly expand the required group (`expand_period`, `expand_account`, `expand_store`) and publish.  
  - **R05–R07:** Additional steps (`load_dictionary`, `map_lines`, `aggregate`) are required for `mapped_rows` or `store_totals`.  

- **Failed Cases:**  
  - **R11–R20:** Attempted operations without prerequisites (e.g., `expand_account` without `account_index`, `aggregate` without `mapped_rows`).  

---

#### **Unresolved Alternatives**  
- **When multiple paths exist:**  
  - If `source_rows` is in `starting_stock`, skip `expand_store` (e.g., R08).  
  - If `account_index` is already present, skip `index_accounts` (e.g., R04).  

- **Ambiguity in Required Output:**  
  - For `source_rows`, ensure `expand_store` is executed (R08).  
  - For `store_totals`, confirm `map_lines` and `aggregate` are completed (R07).  

---

**Summary:**  
Always align operations with the required output, respect dependencies, and reuse existing outputs from `starting_stock` to minimize calls.