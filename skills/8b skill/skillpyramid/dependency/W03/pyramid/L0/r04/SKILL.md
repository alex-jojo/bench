---
name: dependency-w03-r04
description: |
  Provisional Skill: **Joint Shaping and Direct Submission**
---

### Provisional Skill: **Joint Shaping and Direct Submission**  
**Supported Rules:**  
- If the **activated joint** is already present in starting_stock, skip `activate_joint` and proceed to `shape_joint`.  
- After producing `output:shape_joint`, use `finish_work_order` to submit the product if the acceptance rule for `product-solis` requires only `output:activate_joint` and `output:shape_joint`.  

**Observations Establish:**  
- The trajectory succeeded by leveraging the pre-existing `output:activate_joint` and adding `output:shape_joint` via `shape_joint`, then submitting via `finish_work_order`.  
- The inspection after `shape_joint` confirmed both outputs were available, satisfying the acceptance rule.  

**Untested Possibilities:**  
- Other steps (e.g., `form_core`, `treat_core`, `assemble_unit`) might be required in different contexts, but this case does not involve them.  
- The rule assumes `product-solis` acceptance depends only on `output:activate_joint` and `output:shape_joint`; other outputs (e.g., `tune_unit`, `package_unit`) are not required here.  

**Reservations:**  
- This skill applies only when starting_stock includes `output:activate_joint` and the acceptance rule for `product-solis` is met with minimal steps.  
- A single successful case does not confirm this is the only valid pathway; alternative sequences (e.g., calibrating the bench first) might also work but were not tested.
