

**Skill: Sequential Expansion and Dictionary Load for Required Output**  
**Applicability:** Use when a work order requires materializing a specific grouping key (e.g., `period_expanded`, `account_expanded`, `store_expanded`) via expansion tools, with potential dependency on a dictionary load.  

**Rules:**  
1. **Inspect First:** Always start with `inspect` to confirm available outputs and required output status.  
2. **Prerequisite Check:**  
   - If the required output is not present, determine the correct expansion sequence (e.g., `expand_period` → `expand_account` → `expand_store` for `store_expanded`).  
   - If the required output depends on a dictionary (e.g., `mapped_rows`, `account_expanded`), load the dictionary first using `load_dictionary`.  
3. **Ordered Expansions:**  
   - Expand `period` before `account` or `store` if they are interdependent.  
   - Expand `account` before `store` if required by the target output.  
4. **Publish on Success:** Once the required output is materialized (e.g., `period_expanded`), publish immediately.  

**Unresolved Cases:**  
- **Order Ambiguity:** Trajectories like R11 failed due to incorrect tool order (e.g., `index_accounts` before `load_dictionary`).  
- **Dictionary Dependency:** Some work orders (e.g., R04) require dictionary loading, while others (e.g., R01) do not.  
- **Overhead Costs:** Expanding multiple groups (e.g., R03) may deplete work units, requiring careful step selection.  

**Counterexamples:**  
- **R11:** Attempted `index_accounts` without `load_dictionary`, leading to failure.  
- **R12:** Tried `load_dictionary` when it was not required, wasting steps.  

**Resolution Strategy:**  
- Always verify prerequisites via `inspect` before applying tools.  
- Prioritize dictionary loading for outputs requiring it (e.g., `mapped_rows`).  
- Use minimal expansions if the required output is already present.  

**Trajectory Evidence:**  
- **Success (R03):** Expanded `period` → `account` → `store`, then published.  
- **Failure (R11):** Incorrect order (`index_accounts` before `load_dictionary`).  
- **Success (R04):** Loaded dictionary, then published.  

**Conclusion:** This skill ensures correct tool ordering, dictionary loading, and efficient expansion sequences to meet required outputs while minimizing calls. Unresolved dependencies (e.g., dictionary vs. expansion order) require further analysis.