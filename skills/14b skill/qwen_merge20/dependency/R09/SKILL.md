

# Unified Skill: Task Execution Workflow for Worksheet Processing

## **Application Procedure**

1. **Identify Deliverable**  
   - Determine the required output (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`, `store_totals`) from the task description.

2. **Check Starting Stock**  
   - Use `inspect` to verify if the deliverable is already present in `starting_stock`. If yes, **skip further processing** and **publish immediately** (no calls needed).

3. **Expand Groups if Required**  
   - For deliverables like `store_expanded`, `period_expanded`, or `account_expanded`:  
     - Use `expand_store`, `expand_period`, or `expand_account` **only if** the target output is missing.  
     - **Do not** expand groups if the output is already in `starting_stock` (e.g., `store_expanded` from R07).

4. **Prepare Prerequisites for Mapping**  
   - If deliverable requires `mapped_rows`:  
     1. Ensure `dictionary_attached` is present:  
        - Use `load_dictionary` **only if** it is missing (check via `inspect`).  
     2. Ensure `source_rows` is available:  
        - Use `expand_account` to generate `source_rows` if missing (see R08, R15).  
     3. Apply `map_lines` to produce `mapped_rows` (requires both `source_rows` and `dictionary_attached`).

5. **Aggregate if Required**  
   - For deliverables like `store_totals`:  
     - Use `aggregate` **only after** `mapped_rows` is available (see R17).  

6. **Publish When Ready**  
   - Submit the worksheet using `publish` once the deliverable is fully met.  
   - **Do not delay** publication if the deliverable is already satisfied (see R20).

---

## **Conditional Rules**

| **Deliverable**         | **Required Steps**                                                                 | **Exceptions**                                                                 |
|--------------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| `store_expanded`         | Use `expand_store` if missing.                                                    | Skip if already in `starting_stock` (e.g., R07).                               |
| `period_expanded`        | Use `expand_period` if missing.                                                   | Skip if already in `starting_stock` (e.g., R07).                               |
| `account_expanded`       | Use `expand_account` if missing.                                                  | Skip if already in `starting_stock` (e.g., R07).                               |
| `mapped_rows`            | 1. `load_dictionary` (if missing).<br>2. `expand_account` (if `source_rows` missing).<br>3. `map_lines`. | Skip steps if `dictionary_attached` and `source_rows` are already present.     |
| `dictionary_attached`    | Use `load_dictionary` if missing.                                                 | Skip if already in `starting_stock` (e.g., R04).                               |
| `store_totals`           | 1. Generate `mapped_rows` (via `map_lines`).<br>2. Use `aggregate`.               | Skip if `store_totals` is already in `starting_stock`.                        |

---

## **Unresolved Cases**

- **Prerequisite Conflicts**:  
  - Is `index_accounts` a prerequisite for `load_dictionary`? (R12 suggests yes, but R05/R06 do not confirm.)  
  - Can `expand_period` be skipped if `period_expanded` is not required? (Untested in R07.)  

- **Order Independence**:  
  - Could `expand_account` and `expand_store` be reordered without affecting deliverables? (R07 implies no, but R18 shows `expand_account` is critical for `account_expanded`.)  

- **Output Reuse**:  
  - Can `source_rows` be reused for multiple operations (e.g., `map_lines` and `aggregate`) without overwriting? (R20 suggests delayed publication may invalidate `source_rows`.)  

- **Dictionary Dependency**:  
  - Is `dictionary_attached` required for all `map_lines` operations? (R16 confirms yes, but R05/R06 suggest it might not be universal.)  

---

## **Key Constraints**

- **Redundant Processing**:  
  - Applying a tool to generate an output already in `starting_stock` (e.g., `index_accounts` for `account_index`) **voids the candidate** (R14).  

- **Single-Use Processing**:  
  - Each tool can be used **once** per task. Reapplying it after the output is present is invalid.  

- **Resource Management**:  
  - `inspect` is free (no work units), but **every other action consumes 1 work unit**. Prioritize steps that directly contribute to the deliverable.  

- **Publication Timing**:  
  - Publish **immediately** when the deliverable is met. Delaying may lead to overwriting or rejection (R20).  

---

## **Example Workflow for `mapped_rows`**

1. `inspect` → Confirm `mapped_rows` is missing.  
2. `load_dictionary` → If `dictionary_attached` is missing.  
3. `expand_account` → If `source_rows` is missing.  
4. `map_lines` → Generate `mapped_rows`.  
5. `publish` → Submit the worksheet.  

**Avoid**:  
- Using `aggregate` or `expand_store` if not required.  
- Delaying `publish` after `mapped_rows` is available.  

--- 

This skill synthesizes all 20 provisional rules, resolves conflicts by prioritizing observed dependencies, and preserves untested edge cases as unresolved.