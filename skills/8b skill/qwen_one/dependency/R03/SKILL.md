

### Reusable Skill: Match Required Output to Corresponding Tool

**Rules:**
1. **Expanded Outputs** (e.g., `store_expanded`, `account_expanded`, `period_expanded`):  
   Use `expand_store`, `expand_account`, or `expand_period` respectively.  
   *Example:* For `store_expanded`, call `expand_store`.

2. **Index Output** (`account_index`):  
   Use `index_accounts` after ensuring the dictionary is attached (via `load_dictionary` if not already present).

3. **Mapped Rows** (`mapped_rows`):  
   Use `map_lines` after completing `index_accounts` and `expand_period` (or other prerequisites like `expand_account`).

4. **Totals Output** (`store_totals`):  
   Use `aggregate` after mapping lines and expanding groups.

5. **Dictionary Attachment** (`dictionary_attached`):  
   Use `load_dictionary` if the dictionary is not already present in starting_stock.

**Applicability:**  
- Directly maps required outputs to their producing tools.  
- Assumes prerequisites (e.g., `load_dictionary` for `account_index`) are handled before the tool is applied.  
- Works for all trajectories where the required output is explicitly named in the tool’s `produces` field.

**Unresolved Cases:**  
- **Dependency Order:** Some outputs (e.g., `mapped_rows`) require multiple steps (e.g., `index_accounts`, `expand_period`). While the skill identifies the final tool (`map_lines`), the order of prerequisites may vary.  
- **Missing Prerequisites:** If a tool’s prerequisite (e.g., `load_dictionary`) is absent, the tool may fail (e.g., R11, R12). The skill assumes prerequisites are addressed before invoking the tool.  

**Example:**  
For `period_expanded`, use `expand_period` after ensuring `store_expanded` (if needed) and other dependencies.  

This skill optimizes for minimal steps by directly targeting the required output, leveraging tool-specific outputs as described in the interface.