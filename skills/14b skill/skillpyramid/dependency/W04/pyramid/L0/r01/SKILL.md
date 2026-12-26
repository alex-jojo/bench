---
name: dependency-w04-r01
description: |
  Provisional Skill: Direct Core Treatment for Treated Core Output
---

### Provisional Skill: Direct Core Treatment for Treated Core Output

**Supported Rules & Observations:**  
- The `treat_core` tool directly produces the required `output:treat_core` when executed on a workpiece with no prior processing (as indicated by the initial `starting_stock` state).  
- Inspection confirmed availability of `output:treat_core` after treatment, and submission via `finish_work_order` succeeded.  
- No intermediate steps (e.g., `form_core`, `calibrate_bench`) were required for this specific target.  

**Applicability:**  
- This rule applies when the goal is solely to produce `output:treat_core` with no additional product or delivery order constraints.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `treat_core` require prior steps (e.g., `form_core`) if starting stock had different properties? (Not ruled out here, as the initial stock was uncharacterized.)  
- **Evidence-Ruled-Out Case:** The trajectory shows no need for `calibrate_bench` or `inspect` beyond confirming output availability.  

**Alternative Explanations Preserved:**  
- The success of `treat_core` might depend on unobserved properties of the starting stock (e.g., pre-formed core).  
- Other paths (e.g., `form_core` → `treat_core`) might exist but are not required here.  

**Action Guidance:**  
Prioritize `treat_core` directly for this target. Reuse outputs if additional constraints arise.
