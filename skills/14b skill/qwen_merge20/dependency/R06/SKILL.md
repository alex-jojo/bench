

# Synthesized Skill: Task Execution for Worksheet Processing

## Application Procedure
1. **Check Starting Stock**:  
   - Verify `available_outputs` for pre-existing deliverables (`account_expanded`, `period_expanded`, `store_expanded`, `account_index`, `mapped_rows`, `store_totals`).  
   - If deliverable is already met, **publish** immediately.  

2. **Expand Groups as Needed**:  
   - **For `account_expanded`**: Apply `expand_account` if missing.  
   - **For `period_expanded`**: Apply `expand_period` if missing.  
   - **For `store_expanded`**: Apply `expand_store` if missing.  

3. **Index Accounts (if required)**:  
   - If deliverable requires `account_index`, ensure `account_expanded` and `dictionary_attached` are present (via `load_dictionary` if needed). Apply `index_accounts`.  

4. **Map Lines (if required)**:  
   - Ensure `source_rows` is available (via `expand_store`). Apply `map_lines` to produce `mapped_rows`.  

5. **Aggregate (if required)**:  
   - If deliverable requires `store_totals`, apply `aggregate` after `mapped_rows` is available.  

6. **Publish**:  
   - Confirm all deliverable prerequisites are met. Apply `publish` to finalize.  

---

## Conditional Rules

### Deliverable-Specific Requirements
| Deliverable         | Required Operations                                                                 | Prerequisites                          |
|---------------------|--------------------------------------------------------------------------------------|----------------------------------------|
| `account_expanded`  | `expand_account`                                                                    | None (if missing)                      |
| `period_expanded`   | `expand_period`                                                                     | None (if missing)                      |
| `store_expanded`    | `expand_store`                                                                      | None (if missing)                      |
| `account_index`     | `index_accounts` (requires `account_expanded`, `dictionary_attached`)              | `account_expanded`, `dictionary_attached` |
| `mapped_rows`       | `index_accounts` → `expand_store` → `map_lines`                                    | `account_index`, `source_rows`         |
| `store_totals`      | `index_accounts` → `expand_store` → `map_lines` → `aggregate`                      | `mapped_rows`                          |

### Prerequisite Validation
- **`map_lines`** requires:  
  - `account_index` (from `index_accounts`)  
  - `source_rows` (from `expand_store`)  
- **`aggregate`** requires:  
  - `mapped_rows` (from `map_lines`)  
- **`expand_period`** requires:  
  - `mapped_rows` (as per R11)  

### Optimization
- Skip `inspect` if the required output is explicitly known to be missing (e.g., `account_expanded` is not in `available_outputs`).  
- Reuse existing outputs (e.g., `account_index` from `starting_stock`) to avoid redundant steps.  

---

## Unresolved Cases
1. **Order of Expansions**:  
   - Is the order of `expand_account`, `expand_period`, and `expand_store` arbitrary (R08), or does it matter?  
   - Could `expand_store` precede `map_lines` in some contexts?  

2. **Dictionary Attachment**:  
   - Does `load_dictionary` always require `account_expanded` (R14)?  
   - Is `dictionary_attached` a prerequisite for `index_accounts` (R12)?  

3. **Redundant Steps**:  
   - Are expansions like `expand_account` or `expand_period` ever optional if their outputs are already in `starting_stock` (R07)?  
   - Can `map_lines` succeed without `index_accounts` if `account_index` is preloaded (R05)?  

4. **Publication Criteria**:  
   - Why did R20 fail publication despite `source_rows`, `mapped_rows`, and `store_totals` being present?  
   - Are additional deliverable-specific checks (e.g., format, completeness) required beyond output presence?  

---

## Notes
- **Failed submissions** (e.g., R11, R13, R15) confirm that applying operations without prerequisites voids the candidate.  
- **Work units** are critical: avoid applying operations with missing prerequisites to prevent wasting work units.  
- **Publication** is free but irreversible; confirm all deliverable requirements are fully met before invoking it.  

This skill balances tested dependencies with unresolved ambiguities, ensuring agents avoid known pitfalls while accounting for unconfirmed edge cases.