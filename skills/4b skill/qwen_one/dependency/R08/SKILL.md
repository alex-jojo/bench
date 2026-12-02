

**Skill: Sequential Tool Application for Required Output**  
**Applicability:**  
- **Rule 1:** Inspect the worksheet to identify available outputs and required operations.  
- **Rule 2:** Apply the tool corresponding to the required output (e.g., `expand_period` for `period_expanded`, `load_dictionary` for `dictionary_attached`, `map_lines` for `mapped_rows`).  
- **Rule 3:** Ensure prerequisites are met (e.g., load dictionary before mapping, expand accounts before store).  
- **Rule 4:** Publish once the required output is achieved.  

**Unresolved Cases:**  
- **Trajectory R11:** Failed due to invalid `expand_account` after it was already performed.  
- **Trajectory R12:** Failed due to invalid `load_dictionary` without prior account expansion.  
- **Trajectory R13:** Failed to expand `store_expanded` despite prior period expansion.  

**Examples:**  
- **R01:** `inspect → expand_period → publish` (required `period_expanded`).  
- **R05:** `inspect → load_dictionary → expand_store → map_lines → publish` (required `mapped_rows`).  
- **R03:** `inspect → expand_period → expand_account → expand_store → publish` (required `store_expanded`).  

**Key Insight:**  
Always inspect first to confirm available tools and dependencies. Apply tools in order of prerequisites, and publish only after the required output is confirmed. Resolved cases (e.g., R01, R03) follow this pattern, while failures (e.g., R11, R12) result from missing prerequisites or redundant operations.