---
name: dependency-r12-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that applying `map_lines` after `load_dictionary` results in a **candidate void** (terminal failure), ruling out the possibility of successfully completing the work order via this sequence. The evidence confirms that `map_lines` cannot be applied without additional prerequisites (e.g., expanded account/period groups or validated source rows).  

**Supported Rules:**  
- **Rule 1:** `map_lines` requires prerequisite outputs (e.g., `source_rows`, `account_expanded`) to avoid candidate voids.  
- **Rule 2:** `load_dictionary` alone is insufficient to enable `map_lines`; subsequent steps (e.g., expansions) are necessary.  

**Untested Possibility:**  
Whether `map_lines` can succeed if `expand_account` or `expand_period` is performed **before** `load_dictionary` (e.g., to ensure alignment between source data and dictionary keys).  

**Alternative Explanation:**  
The failure could stem from missing `source_rows` (not explicitly listed in `available_outputs` after step 2), rather than the order of operations. The trajectory does not confirm or rule out this ambiguity.  

**Trajectory ID:** R15  
**Observations:**  
- `map_lines` failed with `candidate_void` after `load_dictionary`.  
- `source_rows` was not in `available_outputs` at step 4, potentially blocking `map_lines`.  
- `store_totals` remained unproduced, indicating incomplete processing.
