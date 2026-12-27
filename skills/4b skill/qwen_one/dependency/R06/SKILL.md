

**Skill: Sequential Operation Execution for Required Output**  
**Applicability:**  
- **Required Output:** Use the tool directly corresponding to the target (e.g., `expand_account` for `account_expanded`, `index_accounts` for `account_index`, `map_lines` for `mapped_rows`).  
- **Dependencies:** For complex outputs (e.g., `mapped_rows`), ensure prerequisite operations (e.g., `index_accounts`, `expand_store`) are performed before the final tool.  
- **Publish:** Once the required output is generated, use `publish` to finalize the worksheet.  

**Rules:**  
1. **Direct Tool Use:** For simple outputs (e.g., `account_expanded`, `period_expanded`), apply the corresponding `expand_*` tool.  
2. **Indexing/Mapping:** For `account_index`, use `index_accounts`. For `mapped_rows`, first apply `index_accounts`, then `expand_store`, followed by `map_lines`.  
3. **Aggregation:** For `store_totals`, use `aggregate` after `map_lines`.  
4. **Dictionary Load:** For `dictionary_attached`, use `load_dictionary` if not already present.  

**Unresolved Cases:**  
- **Conflicting Dependencies:** If multiple tools are required but dependencies are unclear (e.g., `source_rows` requires `expand_account`, `expand_period`, and `expand_store` in sequence), ensure all prerequisites are executed in the correct order.  
- **Missing Prerequisites:** If a tool requires a missing prerequisite (e.g., `map_lines` without `index_accounts`), the order must be adjusted to include necessary steps.  

**Example Trajectories:**  
- **R01:** `expand_account` → `publish` (direct output).  
- **R05:** `index_accounts` → `expand_store` → `map_lines` → `publish` (dependent sequence).  
- **R07:** `index_accounts` → `map_lines` → `aggregate` → `publish` (chain of aggregation).  

**Validation:**  
- **Success:** All required outputs are generated in the correct order, leading to `publish` acceptance.  
- **Failure:** If a tool is applied without prerequisites (e.g., `map_lines` before `index_accounts`), the output is voided.  

**Key Insight:**  
The skill hinges on mapping required outputs to their specific tools and ensuring dependencies are resolved before execution. This approach minimizes calls by reusing available outputs and adhering to the order of operations.