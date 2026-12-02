

### Reusable Skill for Ledger Work Orders

**Rule:**  
For a given work order, identify the required output (e.g., `period_expanded`, `account_index`, `mapped_rows`, etc.), then perform the minimal sequence of operations to generate it, ensuring prerequisites are met. Publish once the required output is available.

**Applicability:**  
- **Required Output Mapping:**  
  - `period_expanded`: Use `expand_period`.  
  - `account_expanded`: Use `expand_account`.  
  - `store_expanded`: Use `expand_store`.  
  - `account_index`: Ensure `dictionary_attached` (via `load_dictionary` if missing), then use `index_accounts`.  
  - `mapped_rows`: Ensure `account_index` and `store_expanded` (via `index_accounts` and `expand_store`), then use `map_lines`.  
  - `store_totals`: Ensure `mapped_rows` (via `map_lines`), then use `aggregate`.  
  - `source_rows`: Use `expand_period`, `expand_account`, and `expand_store`.  
  - `dictionary_attached`: Use `load_dictionary` if missing.  

- **Prerequisite Checks:**  
  - If a prerequisite (e.g., `dictionary_attached` for `index_accounts`) is missing from `starting_stock`, perform the required operation (e.g., `load_dictionary`) first.  
  - Operations are single-use; avoid reusing already performed steps.  

**Unresolved Cases:**  
- If a work order requires multiple interdependent outputs (e.g., `store_totals` and `mapped_rows`), prioritize the sequence based on dependency chains (e.g., `map_lines` → `aggregate`).  
- If `starting_stock` includes partial prerequisites (e.g., `dictionary_attached` but not `account_expanded`), infer the missing steps dynamically.  

**Examples from Trajectories:**  
- **R03 (Store handoff):** `expand_period` → `expand_account` → `expand_store` → `publish` (target: `store_expanded`).  
- **R05 (Reporting-line detail):** `index_accounts` → `expand_store` → `map_lines` → `publish` (target: `mapped_rows`).  
- **R11 (Account handoff):** Failed due to missing `dictionary_attached` before `index_accounts`.  

**Counterexamples:**  
- **R12 (Account index handoff):** Failed because `index_accounts` was attempted without `dictionary_attached` (prerequisite not met).  
- **R18 (Store handoff):** Published prematurely without `source_rows` (required output not fully generated).  

**Efficiency:**  
- Use `inspect` sparingly to confirm prerequisites.  
- Prioritize operations that directly generate the required output (e.g., `expand_store` for `store_expanded`) over redundant steps.  

**Publication:**  
- Only call `publish` when the required output is explicitly present in `available_outputs`.