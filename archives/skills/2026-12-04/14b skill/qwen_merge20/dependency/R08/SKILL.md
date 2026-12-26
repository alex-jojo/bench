

# Skill: Task Execution for Worksheet Processing

## Application Procedure

1. **Identify the Required Output**  
   Determine the target deliverable (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `mapped_rows`, `dictionary_attached`, `store_totals`).

2. **Select Appropriate Tools Based on Output**  
   Use the following tool-output mappings:
   - `period_expanded`: Apply `expand_period` (no prerequisites).
   - `account_expanded`: Apply `expand_account` (requires an exposed account group).
   - `store_expanded`: Apply `expand_store` (requires prior expansion of account/store groups or `source_rows`).
   - `mapped_rows`: Apply `map_lines` (requires `source_rows` and `dictionary_attached`).
   - `dictionary_attached`: Apply `load_dictionary` (requires `account_index` or `mapped_rows`).
   - `store_totals`: Apply `aggregate` (requires `mapped_rows`).

3. **Check Prerequisites**  
   Before applying a tool, ensure:
   - `map_lines` requires `source_rows` (from `expand_store` or `source_rows` in `starting_stock`) and `dictionary_attached` (from `load_dictionary`).
   - `load_dictionary` requires `account_index` (from `index_accounts` or `starting_stock`).
   - `expand_account` requires an exposed account group (not guaranteed by prior steps).
   - `expand_store` may require prior expansion of account or period groups (untested in some cases).

4. **Reuse Existing Outputs**  
   Skip tools if their outputs are already present in `starting_stock` or `available_outputs` (e.g., skip `index_accounts` if `account_index` is present).

5. **Publish When Ready**  
   Submit via `publish` once the required output is in `available_outputs`.

---

## Conditional Rules

### ✅ **Direct Output Production**  
- **If the deliverable is `period_expanded`**:  
  Apply `expand_period` immediately. No prerequisites needed.  
- **If the deliverable is `account_expanded`**:  
  Apply `expand_account` only if an exposed account group exists (check via `inspect`).  
- **If the deliverable is `store_expanded`**:  
  Apply `expand_store` after ensuring `source_rows` or prior account/period expansions (untested if redundant).  

### 🔄 **Mapping and Dictionary Dependencies**  
- **To produce `mapped_rows`**:  
  1. Ensure `source_rows` is available (via `expand_store` or `starting_stock`).  
  2. Attach the dictionary via `load_dictionary` (requires `account_index`).  
  3. Apply `map_lines` to generate `mapped_rows`.  
- **To attach the dictionary (`dictionary_attached`)**:  
  Apply `load_dictionary` **only after** `account_index` is available (from `index_accounts` or `starting_stock`).  

### 📦 **Aggregation for Store Totals**  
- **To produce `store_totals`**:  
  Apply `aggregate` **only after** `mapped_rows` is available (via `map_lines`).  

---

## Unresolved Cases

1. **Redundant Expansions**  
   - Is `expand_store` always required for `store_expanded`, or can it be derived from other expansions? (Unconfirmed in R08 vs. R18).  
   - Can `expand_account` or `expand_period` ever suffice for `store_expanded`? (Untested in R08, R18).  

2. **Prerequisite Ambiguity**  
   - Does `expand_account` require an explicitly "exposed" group (R11), or can it be triggered by other steps? (Unresolved).  
   - Does `load_dictionary` require `account_index` or `mapped_rows` (R12), or could it succeed with other dependencies? (Untested).  

3. **Order Flexibility**  
   - Can `expand_account` and `expand_store` be reordered without affecting `source_rows` availability? (Unconfirmed in R08).  
   - Is `index_accounts` ever required for `map_lines` (R16), or is `dictionary_attached` sufficient? (Unresolved).  

4. **Output Reuse**  
   - Can `source_rows` from `starting_stock` be used directly for `mapped_rows` without `map_lines`? (Unconfirmed in R20).  

---

## Example Trajectory

**Target**: `mapped_rows`  
**Steps**:  
1. `inspect` to confirm `source_rows` is in `starting_stock` and `account_index` is present.  
2. `load_dictionary` to attach the dictionary.  
3. `map_lines` to generate `mapped_rows`.  
4. `publish` to complete the task.  

**Failed Case**:  
- Attempting `aggregate` before `map_lines` (R20) voids the candidate, as `store_totals` is irrelevant to `mapped_rows`.  

---

## Notes

- **Failed Actions**: Any tool applied without prerequisites voids the candidate (e.g., `map_lines` without `source_rows`, `expand_account` without an exposed group).  
- **Work Units**: Prioritize steps that avoid redundant processing (e.g., skip `index_accounts` if `account_index` is already present).  
- **Publication**: Only submit when the required output is in `available_outputs`.