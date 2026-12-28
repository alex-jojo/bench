---
name: dependency-r03-r16
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of operations must include `index_accounts` before `map_lines` to ensure the account index is available for mapping.  

**Observed Conditions:**  
- The trajectory failed when `map_lines` was applied without the `account_index`, which was not built.  
- `account_index` was part of the initially missing outputs and was never explicitly called in the steps.  
- The failure of `map_lines` (candidate void) directly links to the absence of the prerequisite `account_index`.  

**Tested Possibility:**  
The tool `map_lines` requires the `account_index` to function, as its description depends on linking source accounts to supplier records. The trajectory’s failure confirms that without `index_accounts`, `map_lines` cannot proceed.  

**Untested Possibility:**  
Could `map_lines` work without `index_accounts` if `source_rows` are explicitly present? The evidence rules this out, as the failure occurred despite `source_rows` being available. The tool’s dependency on the account index is enforced by the system.  

**Alternative Explanation:**  
The failure might also stem from missing prerequisites in the `map_lines` tool (e.g., unprocessed data), but the key evidence is the absence of `account_index`, which is explicitly required by the tool’s purpose.  

**Trajectory ID:** R16  
**Key Observation:** `map_lines` failed due to missing `account_index`, which was never called.
