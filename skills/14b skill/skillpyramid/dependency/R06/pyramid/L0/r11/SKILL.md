---
name: dependency-r06-r11
description: |
  Provisional Skill: **Period Expansion Requires Prior Mapping**
---

### Provisional Skill: **Period Expansion Requires Prior Mapping**

**Observations:**  
In trajectory `R11`, the attempt to call `expand_period` failed immediately, voiding the candidate. The available outputs at that step included `account_index` and `dictionary_attached`, but **not** `mapped_rows` (produced by `map_lines`). The required output `period_expanded` was never generated, and the terminal outcome confirms the work order was scrapped due to invalid processing.

**Established Rule:**  
- **`expand_period` requires `mapped_rows` as a prerequisite.**  
  The failure indicates that `expand_period` cannot be applied without first mapping source rows via `map_lines`. This aligns with the system's dependency logic: processing steps are single-use and void if prerequisites are unmet.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - Expanding a period group (`expand_period`) without first mapping source rows (`map_lines`).  
  - Reordering operations to skip `map_lines` when `mapped_rows` is explicitly required for downstream steps.  

- **Untested:**  
  - Whether `expand_period` could succeed if `map_lines` were applied **after** `expand_period` (though this would likely fail due to the irreversibility of expansions).  
  - Whether `expand_period` could bypass `mapped_rows` if the worksheet already contained pre-mapped data (not confirmed here).  

**Alternative Explanations:**  
- The failure might also stem from an unexposed period group (e.g., if `expand_period` was applied to a group that was never exposed). However, the evidence directly links the void to the missing `mapped_rows`, which is a known prerequisite for period materialization.  

**Applicability:**  
This rule applies to tasks requiring `period_expanded` as a deliverable. Always verify that `mapped_rows` is available **before** invoking `expand_period`.  

**Unresolved Cases:**  
- Whether `expand_period` depends on other prerequisites (e.g., `account_index` or `dictionary_attached`). The trajectory does not confirm this, though the presence of these outputs was not a factor in the failure.
