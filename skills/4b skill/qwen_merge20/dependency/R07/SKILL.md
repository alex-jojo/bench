

```markdown
# Skill: Work Order Execution for Deliverable Output

## Application Procedure

1. **Inspect Available Outputs**  
   Use the `inspect` tool to verify the current worksheet's available outputs and remaining resources.

2. **Determine Required Output**  
   Identify the target deliverable (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `account_index`, `mapped_rows`, `store_totals`, or `source_rows`).

3. **Apply Tools in Required Order**  
   Follow the sequence of operations to materialize the deliverable, ensuring prerequisites are met. Use the following rules to guide tool selection and order.

---

## Conditional Rules

### **1. Deliverable: `period_expanded`**  
- **Required Tool:** `expand_period`  
- **Condition:** `period_expanded` must be explicitly generated.  
- **Failure:** If `period_expanded` is missing, publication is invalid.  
- **Note:** `expand_period` is not dependent on other expansions (e.g., `expand_account` or `expand_store`).

### **2. Deliverable: `account_expanded`**  
- **Required Tool:** `expand_account`  
- **Condition:** `account_expanded` must be explicitly generated.  
- **Failure:** If `account_expanded` is missing, publication is invalid.  
- **Note:** `expand_account` is not dependent on `expand_period` or `expand_store`.

### **3. Deliverable: `store_expanded`**  
- **Required Tool:** `expand_store`  
- **Condition:** `store_expanded` must be explicitly generated.  
- **Failure:** If `store_expanded` is missing, publication is invalid.  
- **Note:** `expand_store` is not dependent on other expansions (e.g., `expand_account` or `expand_period`).

### **4. Deliverable: `account_index`**  
- **Required Tools:**  
  - `load_dictionary` (if not already attached)  
  - `index_accounts`  
- **Condition:**  
  - `dictionary_attached` must be present (via `load_dictionary` if not in starting_stock).  
  - `index_accounts` must be applied after `dictionary_attached`.  
- **Failure:** If `dictionary_attached` is missing or `index_accounts` is applied without it, candidate voids.

### **5. Deliverable: `mapped_rows`**  
- **Required Tools:**  
  - `index_accounts` (requires `dictionary_attached`)  
  - `expand_store` (requires `store_expanded`)  
  - `map_lines`  
- **Condition:**  
  - `account_index` and `store_expanded` must be available.  
  - `map_lines` replaces `source_rows` with `mapped_rows`.  
- **Failure:** If `source_rows` is replaced by `map_lines` and the deliverable is `source_rows`, publication is invalid.

### **6. Deliverable: `store_totals`**  
- **Required Tools:**  
  - `index_accounts` (requires `dictionary_attached`)  
  - `map_lines`  
  - `aggregate`  
- **Condition:**  
  - `account_index`, `mapped_rows`, and `store_expanded` must be available.  
- **Failure:** If `aggregate` is applied without `mapped_rows`, candidate voids.

### **7. Deliverable: `source_rows`**  
- **Required Tools:**  
  - `expand_period`, `expand_account`, `expand_store` (sequence or any order)  
- **Condition:**  
  - `source_rows` must be explicitly present.  
  - `map_lines` cannot be applied (as it replaces `source_rows` with `mapped_rows`).  
- **Failure:** If `map_lines` is applied, publication is invalid.

---

## Unresolved Cases

1. **Alternative Paths to `period_expanded`**  
   - Can `aggregate` or `map_lines` indirectly materialize `period_expanded` without explicitly expanding the period group?  
   - **Evidence:** No. `aggregate` produces `store_totals`, and `map_lines` does not affect period keys.

2. **Reusing `load_dictionary`**  
   - Can `load_dictionary` be reapplied if the dictionary is already attached (e.g., in `starting_stock`)?  
   - **Evidence:** No. Reapplying `load_dictionary` voids the candidate.

3. **Order of Expansions for `store_expanded`**  
   - Is the sequence `expand_period` → `expand_account` → `expand_store` the only valid order?  
   - **Evidence:** No. Independent legal operations may be reordered, but `store_expanded` requires explicit expansion.

4. **`map_lines` and `source_rows` Conflict**  
   - Can `map_lines` be applied alongside `source_rows` if the deliverable is `source_rows`?  
   - **Evidence:** No. `map_lines` replaces `source_rows` with `mapped_rows`, invalidating the deliverable.

5. **`aggregate` vs. `store_expanded`**  
   - Is `aggregate` applicable for `store_expanded`?  
   - **Evidence:** No. `aggregate` produces `store_totals`, not `store_expanded`.

---

## Key Constraints

- **Single-Use Processing:** Once a tool is applied, it cannot be reused. Reapplying it voids the candidate.  
- **Prerequisite Dependencies:** Tools like `index_accounts` or `map_lines` require specific outputs (e.g., `dictionary_attached`, `store_expanded`) to execute.  
- **Publication Rules:**  
  - Publication is only valid when the required output is explicitly present.  
  - If the required output is missing, publication is rejected, and the order ends.

---

## Example Workflow

For deliverable `store_totals`:  
1. `inspect` → confirm `source_rows` and `period_expanded` are available.  
2. `expand_period` → `period_expanded` (if not already present).  
3. `expand_account` → `account_expanded` (if not already present).  
4. `load_dictionary` → `dictionary_attached` (if not in starting_stock).  
5. `index_accounts` → `account_index`.  
6. `expand_store` → `store_expanded`.  
7. `map_lines` → `mapped_rows`.  
8. `aggregate` → `store_totals`.  
9. `publish` → confirm `store_totals` is present.

```