

```markdown
# Skill: Optimal Processing Workflow for Deliverable Outputs

## Application Procedure

1. **Identify Deliverable Output**  
   Determine the required output (e.g., `account_expanded`, `mapped_rows`, `store_totals`, etc.) from the work order.

2. **Check Starting Stock**  
   Inspect `available_outputs` to confirm if the deliverable is already present in `starting_stock`. If present, proceed to `publish`.

3. **Expand Groups as Needed**  
   Apply `expand_account`, `expand_period`, or `expand_store` to unlock nested data.  
   - **`expand_store`** is required for `source_rows` (prerequisite for `map_lines`).  
   - **`expand_account`/`expand_period`** may be needed for group-level data but do not generate `source_rows` alone.

4. **Attach Dictionary if Required**  
   If `dictionary_attached` is missing, apply `load_dictionary` before `index_accounts` (prerequisite for `map_lines`).

5. **Index Accounts**  
   Apply `index_accounts` to generate `account_index` (required for `map_lines`).

6. **Map Lines**  
   Apply `map_lines` only if `source_rows` and `account_index` are present. This produces `mapped_rows` (required for `store_totals` and some deliverables).

7. **Aggregate if Needed**  
   Apply `aggregate` after `map_lines` to generate `store_totals` (required for deliverables like `store_totals`).

8. **Publish**  
   Submit the worksheet when the deliverable is present in `available_outputs`. Avoid processing steps that replace required outputs (e.g., `map_lines` invalidates `source_rows`).

---

## Conditional Rules

### Prerequisites
- **`index_accounts`** → Requires `dictionary_attached`.  
- **`map_lines`** → Requires `source_rows` (from `expand_store`) and `account_index` (from `index_accounts`).  
- **`aggregate`** → Requires `mapped_rows` (from `map_lines`).  
- **`expand_store`** → Required for `source_rows` (deliverables like `source_rows` or `mapped_rows`).  

### Order Dependencies
- **`load_dictionary`** → Must precede `index_accounts`.  
- **`map_lines`** → Must precede `aggregate`.  
- **`expand_store`** → Must be applied before `map_lines` or `index_accounts` if `source_rows` are missing.  

### Conflict Resolution
- If `expand_account`/`expand_period` are applied before `expand_store`, they do not unlock `source_rows` (see R18).  
- Redundant operations (e.g., `load_dictionary` when `dictionary_attached` is already present) void the candidate (see R14).  
- Applying `aggregate` before `map_lines` voids the candidate (see R17).  

---

## Unresolved Cases

- **Alternative Paths**:  
  - Can `expand_account` or `expand_period` be skipped if their outputs are not required for the deliverable? (Unresolved; R03–R05 suggest it depends on the target.)  
  - Could `map_lines` be applied without `expand_store` if `source_rows` are already present? (Unresolved; R15 shows failure without `source_rows`.)  

- **Prerequisite Conflicts**:  
  - Does `map_lines` require `period_expanded` or `store_expanded` in addition to `source_rows` and `account_index`? (Unresolved; R11–R16 suggest dependencies vary.)  

- **Resource Constraints**:  
  - How to handle cases where work units are insufficient to complete the full sequence? (Unresolved; R06 shows 4 work units are needed for `mapped_rows`.)  

---

## Example Workflows

### Deliverable: `mapped_rows`
1. `expand_store` → `source_rows`  
2. `load_dictionary` → `dictionary_attached`  
3. `index_accounts` → `account_index`  
4. `map_lines` → `mapped_rows`  
5. `publish`  

### Deliverable: `store_totals`
1. `expand_store` → `source_rows`  
2. `load_dictionary` → `dictionary_attached`  
3. `index_accounts` → `account_index`  
4. `map_lines` → `mapped_rows`  
5. `aggregate` → `store_totals`  
6. `publish`  

### Deliverable: `account_expanded`
1. `expand_account` → `account_expanded`  
2. `publish`  
```