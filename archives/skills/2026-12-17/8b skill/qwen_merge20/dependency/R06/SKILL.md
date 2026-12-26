

# Markdown Skill: Task Execution for Deliverable Compliance

## Application Procedure
1. **Initial Inspection**: Use `inspect` to verify available outputs and determine missing prerequisites.
2. **Prerequisite Validation**: 
   - If `dictionary_attached` is missing, apply `load_dictionary`.
   - If `account_index` is missing, apply `index_accounts`.
   - If `source_rows` are required, expand `account`, `period`, and `store` groups in sequence.
3. **Deliverable-Specific Steps**:
   - For `account_expanded`: Apply `expand_account` directly.
   - For `period_expanded`: Apply `expand_period` after ensuring prerequisites (e.g., `dictionary_attached`).
   - For `store_expanded`: Apply `expand_store` after prerequisites (e.g., `account_expanded`).
   - For `mapped_rows`: 
     - Ensure `account_index` and `store_expanded` are present.
     - Apply `map_lines` to generate `mapped_rows`.
   - For `store_totals`: 
     - Apply `aggregate` after `mapped_rows` is available.
4. **Publication**: Use `publish` only when the deliverable output (e.g., `mapped_rows`, `store_totals`) is fully generated and no prerequisites are missing.

---

## Conditional Rules

### **Rule 1: Direct Expansion for Simple Outputs**
- **If** the required output is `account_expanded`, `period_expanded`, or `store_expanded` **and** the base worksheet is available:
  - Apply `expand_account`, `expand_period`, or `expand_store` directly.
  - **Do not** use intermediate steps like `load_dictionary` or `map_lines` unless prerequisites are missing.
  - **Exception**: If the deliverable requires nested groups (e.g., `store_expanded` after `account_expanded`), expand outer groups first.

### **Rule 2: Dictionary and Indexing Prerequisites**
- **If** `dictionary_attached` is missing:
  - Apply `load_dictionary` **before** `index_accounts` or `map_lines`.
  - **Exception**: If `dictionary_attached` is already in `starting_stock`, skip this step.
- **If** `account_index` is missing:
  - Apply `index_accounts` **after** `dictionary_attached` is present.
  - **Exception**: If `account_index` is already available, skip this step.

### **Rule 3: Mapping Lines Requirements**
- **If** `mapped_rows` is the deliverable:
  - Ensure `account_index` and `store_expanded` are present.
  - Apply `map_lines` **only** after these prerequisites.
  - **Exception**: If `source_rows` are already available (e.g., via group expansions), skip `store_expanded`.

### **Rule 4: Aggregation for Totals**
- **If** `store_totals` is the deliverable:
  - Apply `aggregate` **after** `mapped_rows` is generated.
  - **Exception**: If totals are not required, skip aggregation.

### **Rule 5: Publication Conditions**
- **Only** publish when:
  - The deliverable output (e.g., `mapped_rows`, `store_totals`) is present.
  - All prerequisites for the deliverable are met.
  - **No** missing outputs or voided candidates exist.

---

## Unresolved Cases

1. **Group Expansion Order**:
   - If `store_expanded` requires nested groups (e.g., `account_expanded`), the correct sequence is unclear. Trajectory R13 shows failure without explicit prerequisites, but success may depend on context.

2. **Redundant Operations**:
   - If `dictionary_attached` is already present, reapplying `load_dictionary` voids the candidate (R14). However, this is case-specific and may vary with tool versions.

3. **Mapping Without Source Rows**:
   - `map_lines` fails if `source_rows` are missing (R15). No tool generates `source_rows`, making it a critical prerequisite for mapping.

4. **Aggregate Dependency**:
   - `aggregate` may be required for `store_totals` (R07), but its necessity depends on deliverable requirements. Trajectory R20 shows rejection despite steps, indicating potential unmet prerequisites.

5. **Expanded Group Precedence**:
   - Expanding `period` or `store` groups may require prior expansions (e.g., `account_expanded`). Trajectory R11 shows failure without prerequisites, but success may vary.

---

## Notes
- **Conflict Resolution**: Overlapping rules (e.g., `expand_store` vs. `map_lines`) apply under distinct conditions. Always verify prerequisites before applying tools.
- **Efficiency**: Use `inspect` to avoid redundant steps and minimize calls.
- **Failure Handling**: A failed submission (e.g., R12) only invalidates the observed case, not the rule itself. Reattempt with corrected prerequisites.

--- 

This skill synthesizes all 20 sources into a structured, executable guide while preserving distinct cases and unresolved dependencies.