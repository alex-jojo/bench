

### Skill: Sequential Expansion and Dictionary Loading for Required Outputs

**Applicable Rules:**
1. **Inspect First**: Begin with `inspect` to understand available outputs and prerequisites.
2. **Expand Groups in Order**: Expand `store`, then `period`, then `account` if required, ensuring outermost groups are opened first.
3. **Load Dictionary if Needed**: Use `load_dictionary` when the required output depends on account codes.
4. **Map or Aggregate**: Apply `map_lines` for reporting lines or `aggregate` for totals based on the target output.
5. **Publish Final Output**: Submit the worksheet once all required outputs are materialized.

**Unresolved Cases:**
- **Order of Indexing and Dictionary Loading**: In some cases, `index_accounts` must precede `load_dictionary` (e.g., R06), while others load the dictionary first (e.g., R05). This depends on starting stock and prerequisites.
- **Prerequisite Conflicts**: If a tool is already applied (e.g., `expand_store` in R11), reapplying it voids the order. Always verify available outputs before proceeding.

**Supported by Trajectories:**
- **R01**: `inspect` → `expand_store` → `publish` (store_expanded).
- **R02**: `inspect` → `expand_store` → `expand_period` → `publish` (period_expanded).
- **R03**: `inspect` → `expand_store` → `expand_period` → `expand_account` → `publish` (account_expanded).
- **R04**: `inspect` → `load_dictionary` → `publish` (dictionary_attached).
- **R05/R06/R10**: `inspect` → `load_dictionary` → `expand_account` → `map_lines` → `publish` (mapped_rows).
- **R07/R08**: `inspect` → `load_dictionary` → `map_lines` → `aggregate` → `publish` (store_totals, source_rows).

**Key Insight**: The correct sequence depends on the required output and starting stock. Always validate available outputs and prerequisites before applying tools to avoid voiding the order.