

# Skill: Optimize Data Preparation Workflow for Target Outputs

## Application Procedure

1. **Inspect the worksheet** to confirm available outputs and remaining work units.
2. **Identify the required deliverable** (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`).
3. **Apply necessary expansions** based on deliverable:
   - For `account_expanded`: Use `expand_account` if not in `starting_stock`.
   - For `store_expanded`: Use `expand_store` if not in `starting_stock`.
   - For `period_expanded`: Use `expand_period` if not in `starting_stock`.
   - For `source_rows`: Expand `period`, `store`, and/or `account` groups if missing.
4. **Load dictionary** (`load_dictionary`) if `dictionary_attached` is required and missing.
5. **Map lines** (`map_lines`) to assign reporting lines to postings if `mapped_rows` is required and `source_rows` are available.
6. **Aggregate** (`aggregate`) to compute `store_totals` only if `mapped_rows` is already present.
7. **Publish** when the worksheet meets the deliverable, ensuring all required outputs are available.

---

## Conditional Rules

### **Expansion Dependencies**
- **Account Expansion**: Required for `account_expanded` or if `source_rows` depend on account data (e.g., mapping). Skip if `account_expanded` is already in `starting_stock`.
- **Store Expansion**: Required for `store_expanded` or if `source_rows` depend on store data. Skip if `store_expanded` is already available.
- **Period Expansion**: Required for `period_expanded` or to unlock `source_rows` if missing. Skip if `period_expanded` is already present.

### **Mapping and Aggregation**
- **Map Lines (`map_lines`)**: Mandatory for `mapped_rows`. Requires `source_rows` and `dictionary_attached` (via `load_dictionary` if not in `starting_stock`).
- **Aggregate (`aggregate`)**: Only valid if `mapped_rows` is present. Outputs `store_totals`, which is required for deliverables like "Store totals."

### **Dictionary Attachment**
- **Load Dictionary (`load_dictionary`)**: Required if `dictionary_attached` is missing from `starting_stock`. Must precede `map_lines` or `index_accounts` if dependencies exist.

### **Redundancy Avoidance**
- **Do not reuse tools** that generate outputs already in `starting_stock` (e.g., `index_accounts` if `account_index` is already available). This voids the candidate.
- **Avoid unnecessary expansions** if the deliverable does not require their outputs (e.g., `expand_account` for a `store_expanded` task).

---

## Unresolved Cases

### **Ambiguity in Prerequisites**
- **`expand_period` vs. `expand_account` for `source_rows`**: Trajectory R08 required all three expansions, but R05 used only `expand_period`. It is unclear if fewer expansions suffice in other cases.
- **`load_dictionary` as a prerequisite for `map_lines`**: R16 suggests it is required, but R06 completed `map_lines` without it. This conflict remains unresolved.

### **Order of Operations**
- **`map_lines` before `expand_store`**: R11 voided the candidate when `expand_store` was attempted before `map_lines`. However, it is unclear if this is a universal rule or specific to the worksheet configuration.
- **`aggregate` without `map_lines`**: R17 failed `aggregate` without `mapped_rows`, but it is uncertain if `aggregate` could ever succeed without mapping.

### **Deliverable-Specific Exceptions**
- **`dictionary_attached` as a standalone deliverable**: R19 confirms `load_dictionary` is mandatory, but it is unclear if other expansions (e.g., `expand_account`) are ever required for this task.
- **`source_rows` as a deliverable**: R08 required multiple expansions, but R20 showed `source_rows` could be available after `expand_period` alone. Whether this is sufficient depends on the deliverable’s exact requirements.

---

## Notes

- **Work Units**: Prioritize steps that cost work units (e.g., `expand`, `map`, `aggregate`) to avoid exhausting resources before completing the deliverable.
- **Publication**: Always verify all required outputs are in `available_outputs` before publishing. Use `inspect` to confirm this.
- **Single-Use Processing**: Once a tool is applied, it cannot be reused. Plan steps carefully to avoid irreversible voids.