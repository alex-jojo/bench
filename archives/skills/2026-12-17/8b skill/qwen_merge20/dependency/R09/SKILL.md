

# Skill: Integrated Processing for Deliverable-Specific Workflows

## Application Procedure
1. **Determine the required deliverable** from the task (e.g., `store_expanded`, `mapped_rows`, `store_totals`, etc.).
2. **Check starting_stock** for pre-existing outputs (e.g., `account_index`, `dictionary_attached`, `source_rows`).
3. **Follow conditional rules** based on the deliverable and available outputs, applying tools in the correct order.
4. **Publish** when the worksheet meets the deliverable requirements.

---

## Conditional Rules

### **Rule 1: Direct Expansion for Single-Group Outputs**
- **If** the required output is `store_expanded`, `period_expanded`, or `account_expanded`:
  - **Apply** `expand_store`, `expand_period`, or `expand_account` respectively.
  - **Do not** apply other tools (e.g., `load_dictionary`, `map_lines`) unless the deliverable explicitly requires them.
  - **Exception**: If the deliverable requires aggregation (e.g., `store_totals`), skip this rule and proceed to Rule 3.

### **Rule 2: Dictionary Attachment as a Prerequisite**
- **If** the deliverable requires `mapped_rows`, `store_totals`, or `dictionary_attached`:
  - **Check** if `dictionary_attached` is in `starting_stock` or `available_outputs`.
  - **If not**, apply `load_dictionary` to attach the dictionary.
  - **Failure**: If `load_dictionary` fails (e.g., due to missing inputs), the deliverable cannot proceed (see R12, R13).

### **Rule 3: Mapping and Aggregation for Structured Outputs**
- **If** the deliverable is `mapped_rows` or `store_totals`:
  - **Ensure** `source_rows` is available (via expansions or starting_stock).
  - **Apply** `map_lines` after `load_dictionary` and group expansions (e.g., `expand_account`, `expand_period`).
  - **If** `store_totals` is required:
    - **Apply** `aggregate` after `map_lines` to produce totals.
  - **Failure**: If `map_lines` fails, check for missing `source_rows` (R15) or unattached dictionary (R16).

### **Rule 4: Avoid Reapplying Single-Use Tools**
- **If** `account_index` or `dictionary_attached` is already in `available_outputs`:
  - **Skip** `index_accounts` or `load_dictionary` to prevent voiding the candidate (R14).
  - **Exception**: If the deliverable requires reindexing or reloading, apply the tool explicitly.

### **Rule 5: Group Expansion Order for Source Rows**
- **If** `source_rows` is required and not in `starting_stock`:
  - **Expand** groups in this order: `expand_store` → `expand_period` → `expand_account` (R08).
  - **Do not** skip expansions unless `source_rows` is already available.

### **Rule 6: Publication Conditions**
- **Publish** only if the deliverable is fully met:
  - For `store_expanded`: Ensure `store_expanded` is in `available_outputs`.
  - For `mapped_rows`: Ensure `mapped_rows` is generated after `map_lines`.
  - For `store_totals`: Ensure `store_totals` is generated after `aggregate`.
  - **Failure**: If publication fails, verify all prerequisites (e.g., missing outputs, incorrect order).

---

## Unresolved Cases

1. **Conflicting Prerequisites**:
   - **Scenario**: `expand_period` requires the period group to be the outermost exposed group (R11), but this depends on unobserved group states.
   - **Uncertainty**: The exact conditions for `expand_period` success remain unresolved.

2. **Optional Steps**:
   - **Scenario**: Could `expand_store` or `expand_account` be skipped if the deliverable does not require store/account-level data?
   - **Uncertainty**: The evidence does not confirm this for all cases (R03, R07).

3. **Redundant Expansions**:
   - **Scenario**: If `source_rows` is already in `starting_stock`, are expansions unnecessary?
   - **Uncertainty**: The trajectory in R08 suggests expansions are required, but this may vary by starting_stock.

4. **Aggregation vs. Mapping**:
   - **Scenario**: Does `aggregate` require `mapped_rows` as input, or can it operate on raw data?
   - **Uncertainty**: R17 shows `aggregate` failed without `map_lines`, but this may not apply universally.

---

## Notes
- **Single-Use Constraints**: Applying a tool already performed voids the candidate (R14, R15). Always check `available_outputs` before applying tools.
- **Error Handling**: If a tool fails (e.g., `load_dictionary`), the deliverable cannot proceed. Re-evaluate prerequisites.
- **Efficiency**: Prioritize direct expansions for single-group outputs (R01–R03) to minimize calls.

--- 

This skill synthesizes all 20 sources into a structured workflow, resolving conflicts where possible and preserving unresolved dependencies.