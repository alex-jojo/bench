

### Reusable Skill: **Determine Required Output and Sequence Expansions with Prerequisites**

**Rule 1: Required Output Drives Tool Selection**  
- If the required output is `period_expanded`, `store_expanded`, or `account_expanded`, perform the corresponding `expand_*` tool directly (e.g., `expand_period` for `period_expanded`).  
- If the required output is `account_index`, use `index_accounts` after ensuring `dictionary_attached` is present (via `load_dictionary` if missing).  
- If the required output is `mapped_rows`, sequence: `index_accounts` → `expand_account` → `map_lines`.  
- If the required output is `store_totals`, sequence: `index_accounts` → `expand_account` → `map_lines` → `aggregate`.  

**Rule 2: Prerequisites Must Be Met Before Expansion**  
- `expand_account` requires `dictionary_attached` (load it via `load_dictionary` if missing).  
- `index_accounts` requires `dictionary_attached` and `account_expanded` (expand account first if needed).  
- `map_lines` requires `account_index` and `source_rows` (generate via `index_accounts` and `expand_account`).  

**Rule 3: Publish Only When Required Output Is Present**  
- Confirm the required output exists in `available_outputs` before calling `publish`.  

**Unresolved Alternatives**  
- When multiple paths could generate the required output (e.g., `store_expanded` via `expand_store` or `expand_account`), prioritize the shortest valid sequence.  
- If `dictionary_attached` is missing but not required for the task (e.g., `period_expanded`), skip `load_dictionary`.  

**Examples from Trajectories**  
- **Success (R01):** Required `period_expanded` → `expand_period` → `publish`.  
- **Success (R05):** Required `mapped_rows` → `index_accounts` → `expand_account` → `map_lines` → `publish`.  
- **Failure (R11):** Attempted `expand_store` without `dictionary_attached` (prerequisite missing).  

**Counterexample Check**  
- **R18:** Published without `source_rows` (required for `source_rows` output) → rejected.  
- **R19:** Published without `account_index` (required output missing) → rejected.  

**Efficiency Tip**  
- Use `inspect` to verify prerequisites (e.g., `dictionary_attached`, `source_rows`) before costly operations.