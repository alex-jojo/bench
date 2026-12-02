

# Skill: Optimal Workflow for Deliverable Generation

## Application Procedure
1. **Identify Deliverable Type**  
   Determine the required output (e.g., `account_expanded`, `mapped_rows`, `store_totals`) from the task description.

2. **Check Prerequisites**  
   Use `inspect` to verify availability of required inputs (e.g., `dictionary_attached`, `source_rows`, `account_expanded`). If missing, apply corresponding tools (e.g., `load_dictionary`, `expand_account`).

3. **Execute Tool Sequence**  
   Follow the sequence of tools based on deliverable type (see Conditional Rules below).

4. **Publish When Ready**  
   Call `publish` only when all required outputs for the deliverable are present in `available_outputs`.

---

## Conditional Rules

### **Direct Expansion for Simple Deliverables**
- **If deliverable is `account_expanded`, `period_expanded`, or `store_expanded`:**
  - Apply `expand_account`, `expand_period`, or `expand_store` directly.  
  - **No prerequisites** (unless explicitly stated in a conflicting case).  
  - **Example:** R01, R02, R03.

### **Mapping Requires Indexing and Group Expansion**
- **If deliverable is `mapped_rows`:**
  - **Sequence:** `index_accounts` → `expand_store` → `map_lines` → `publish`.  
  - **Prerequisites:**  
    - `dictionary_attached` (must be preloaded or generated via `load_dictionary`).  
    - `source_rows` (available via `expand_store` or starting_stock).  
  - **Note:** `expand_period` may be required in some cases (R10), but not all (R05).  
  - **Failure Condition:** Skip `index_accounts` → `map_lines` fails (R16).

### **Aggregation for Store Totals**
- **If deliverable is `store_totals`:**
  - **Sequence:** `index_accounts` → `map_lines` → `aggregate` → `publish`.  
  - **Prerequisites:**  
    - `dictionary_attached` (must be preloaded).  
    - `source_rows` (via `expand_store` or starting_stock).  
  - **Failure Condition:** Skip `map_lines` → `aggregate` fails (R17).

### **Dictionary Dependency**
- **If `index_accounts` fails:**
  - Ensure `dictionary_attached` is present (via `load_dictionary`).  
  - **Example:** R12 (failure due to missing `dictionary_attached`).  
  - **Note:** `load_dictionary` must precede `expand_account` (R14).

### **Source Rows Requirement**
- **If `map_lines` fails:**
  - Ensure `source_rows` is available (via `expand_store` or starting_stock).  
  - **Example:** R15 (failure due to missing `source_rows`).  
  - **Note:** `expand_account` or `expand_period` alone cannot generate `source_rows` (R18).

---

## Unresolved Cases

1. **Tool Order Conflicts**  
   - **`expand_period` after `index_accounts`** may void the candidate (R11).  
   - **`expand_store` after `load_dictionary`** may fail if prerequisites are missing (R13).  
   - **`aggregate` before `map_lines`** voids the candidate (R17).  

2. **Ambiguous Dependencies**  
   - **`source_rows` generation:** May require `expand_store` (R18) or other untested tools.  
   - **`account_index` vs. `account_expanded`:** Conflicting requirements (R05 vs. R19).  

3. **Single-Use Constraints**  
   - Reapplying a tool (e.g., `expand_account`) after its output is available voids the candidate (R01, R02).  
   - Skipping a prerequisite (e.g., `index_accounts`) leads to irreversible failure (R16).  

4. **Generalization Limitations**  
   - **`expand_account` sufficiency:** Valid for `account_expanded` (R01), but not for derived outputs like `mapped_rows` (R05).  
   - **`load_dictionary` necessity:** Required for `index_accounts` (R12), but not always (R06).  

---

## Reservations
- **Rule Scope:** This skill applies to the observed trajectories (R01–R20). Generalizations may fail in untested configurations.  
- **Tool Order:** Conflicts in tool order (e.g., `expand_period` vs. `index_accounts`) require explicit validation.  
- **Prerequisite Checks:** Always use `inspect` to verify availability before applying tools.  

--- 

This skill synthesizes all observed patterns, prioritizing minimal calls and explicit prerequisites while documenting unresolved ambiguities.