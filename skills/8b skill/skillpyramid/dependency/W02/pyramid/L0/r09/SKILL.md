---
name: dependency-w02-r09
description: |
  Provisional Skill: **Product-Nova Assembly via Sequential Processing**
---

### Provisional Skill: **Product-Nova Assembly via Sequential Processing**  
**Supported Rules:**  
1. **Dependency Chain:**  
   - `treat_core` (pre-existing in starting_stock) is a prerequisite.  
   - Outputs must be generated in this order: `activate_joint` → `calibrate_bench` → `form_core` → `shape_joint` → `assemble_unit` → `tune_unit`.  
   - Final submission requires `finish_work_order` after all six outputs are available.  

2. **Acceptance Condition:**  
   - A product-nova is qualified if all six outputs (`activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, `assemble_unit`, `tune_unit`) are present.  

**Observations Establish:**  
- The trajectory confirms that sequential execution of these steps, starting with `treat_core`, achieves successful submission.  
- Each step’s output is additive and required for subsequent operations.  

**Untested Possibility:**  
- Alternative ordering of independent operations (e.g., `calibrate_bench` before `activate_joint`) may or may not work. The evidence does not rule this out, as the instance’s rules permit reordering of independent legal operations.  

**Reservations:**  
- This sequence is optimal for the observed case but cannot be generalized as a universal rule.  
- The role of `treat_core` as a starting point assumes it is always pre-activated, which may vary in other contexts.  

**Citation:**  
Steps 1–6 in trajectory R09 demonstrate the dependency chain, and step 7’s successful submission validates the acceptance rule.
