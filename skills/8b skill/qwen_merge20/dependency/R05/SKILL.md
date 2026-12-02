

```markdown
# Skill: Comprehensive Worksheet Processing for Deliverable Fulfillment

## Application Procedure
1. **Inspect Initial State**  
   Use `inspect` to identify `starting_stock`, `available_outputs`, and missing prerequisites.  
   - If `dictionary_attached` is missing, execute `load_dictionary` (Rule 1).  
   - If `source_rows` is missing, execute `expand_store` (Rule 2).  
   - If `account_expanded` is required, execute `expand_account` (Rule 3).  
   - If `period_expanded` is required, execute `expand_account` → `expand_period` (Rule 4).  
   - If `store_expanded` is required, execute `expand_store` (Rule 5).  

2. **Map Dependencies**  
   - If `mapped_rows` is the deliverable:  
     - Ensure `dictionary_attached` is present (via `load_dictionary` if missing).  
     - Ensure `source_rows` is present (via `expand_store` if missing).  
     - Execute `map_lines` to produce `mapped_rows` (Rule 6).  
   - If `store_totals` is the deliverable:  
     - Ensure `dictionary_attached` is present (via `load_dictionary`).  
     - Ensure `mapped_rows` is present (via `map_lines`).  
     - Execute `aggregate` to produce `store_totals` (Rule 7).  

3. **Publish**  
   - Only publish if all required outputs (e.g., `mapped_rows`, `store_totals`, or `account_expanded`) are present.  
   - Avoid redundant operations (e.g., reusing `expand_store` after it’s already applied).  

---

## Conditional Rules

### Rule 1: Dictionary Attachment  
- **If** `dictionary_attached` is not in `starting_stock` or `available_outputs`:  
  - Execute `load_dictionary` to attach the dictionary.  
  - **Failure**: If `load_dictionary` fails (e.g., missing dictionary), void the candidate (per R12).  

### Rule 2: Store Expansion for `source_rows`  
- **If** `source_rows` is missing and `expand_store` is required:  
  - Execute `expand_store` to unlock `source_rows` (R05, R08).  
  - **Failure**: Skipping `expand_store` voids the candidate (R13).  

### Rule 3: Direct Account Expansion  
- **If** deliverable is `account_expanded` and no dependencies exist:  
  - Execute `expand_account` and publish immediately (R01).  
  - **Exception**: If `mapped_rows` or `store_totals` are required, this step is insufficient (R01).  

### Rule 4: Period Expansion Precedence  
- **If** deliverable is `period_expanded`:  
  - Execute `expand_account` → `expand_period` → `publish` (R02).  
  - **Exception**: If `store_expanded` is required, expand `store` first (R13).  

### Rule 5: Store Expansion for Deliverables  
- **If** deliverable is `store_expanded`:  
  - Execute `expand_store` directly (R03).  
  - **Exception**: If `source_rows` is required, `expand_store` unlocks it (R05).  

### Rule 6: Mapping for `mapped_rows`  
- **If** deliverable is `mapped_rows`:  
  - Ensure `dictionary_attached` and `source_rows` are present.  
  - Execute `map_lines` to produce `mapped_rows` (R05, R06).  
  - **Failure**: Missing `dictionary_attached` or `source_rows` voids the candidate (R15, R16).  

### Rule 7: Aggregation for `store_totals`  
- **If** deliverable is `store_totals`:  
  - Ensure `mapped_rows` is present.  
  - Execute `aggregate` to produce `store_totals` (R07).  
  - **Exception**: If `store_expanded` is required, skip `aggregate` (R17).  

---

## Unresolved Cases

1. **Order of Group Expansions**:  
   - Conflicting evidence: R02 (period before store), R13 (store before period), and R08 (period, store, account).  
   - **Resolution**: Prioritize `expand_store` if `source_rows` is required; otherwise, follow the outermost group rule (R10).  

2. **Redundant Operations**:  
   - If an output (e.g., `account_index`) is already in `starting_stock`, skip its generating tool (e.g., `index_accounts`) to avoid voiding (R14).  

3. **Tool-Specific Constraints**:  
   - `map_lines` fails without `source_rows` (R15) or `dictionary_attached` (R16).  
   - `expand_period` voids the candidate if `mapped_rows` is missing (R11).  

4. **Generalization Limits**:  
   - Rules apply only to deliverables explicitly mentioned (e.g., `mapped_rows`, `store_expanded`).  
   - Sequences like `expand_account → expand_period` are valid for period-specific deliverables but may vary for others.  

---

## Notes  
- **Efficiency**: Minimize calls by reusing existing outputs (e.g., skip `load_dictionary` if `dictionary_attached` is already present).  
- **Failure Handling**: A voided candidate in one case does not invalidate the skill for others.  
- **Context-Specific**: This skill is tailored to the observed instance and may require adjustments for new deliverables.  
```