---
name: dependency-r06-r11
description: |
  Provisional Skill: Prerequisite Mapping for Period Expansion
---

### Provisional Skill: Prerequisite Mapping for Period Expansion

**Supported Rule:**  
To expand the period (`expand_period`), the worksheet must first produce `mapped_rows` via `map_lines`. The trajectory shows that attempting `expand_period` without prior mapping caused a voided candidate, confirming that `mapped_rows` is a prerequisite for `expand_period`.

**Applicability:**  
- **Required Output:** `period_expanded` (target of the work order).  
- **Dependency Chain:**  
  `map_lines` (produces `mapped_rows`) → `expand_period` (produces `period_expanded`).  
- **Observations:**  
  - In trajectory R11, `expand_period` failed after `load_dictionary` and `index_accounts`, which do not generate `mapped_rows`.  
  - The terminal state explicitly notes the work order was "scrapped" due to the voided candidate.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` succeed if `map_lines` is executed first? (Not confirmed here.)  
- **Alternative Explanations:** The failure might also depend on other missing prerequisites (e.g., `source_rows`), but the evidence directly links the void to the absence of `mapped_rows`.  

**Actionable Insight:**  
Prioritize `map_lines` before `expand_period` to satisfy dependencies. Reordering steps to include mapping first may resolve the void.  

**Cited Trajectory:**  
- R11: `expand_period` failed after missing `mapped_rows`, leading to work order termination.
