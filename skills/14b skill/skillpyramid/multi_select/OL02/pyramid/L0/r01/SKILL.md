---
name: multi-select-ol02-r01
description: |
  Provisional Skill for Onboarding Letter Sections
---

### Provisional Skill for Onboarding Letter Sections

**Rule:**  
Include sections **a** (position/start date), **b** (contact info), and **f** (access slot) when `normally_remote` is **true** and `cross_city_move` is **true**. Exclude section **y** (benefit) unless `support_requested` is **true**.

**Evidence from Trajectory R01:**  
- Sections **a**, **b**, and **f** were rewarded (1 point each), indicating they are required under these conditions:  
  - `normally_remote` = true  
  - `cross_city_move` = true  
- Section **y** was unrewarded (0 points), suggesting it is **not required** when `support_requested` = false.  
- The final draft included **y** erroneously, contributing to the task failure (`task_success` = false).  

**Unresolved Alternatives:**  
- The policy may require additional sections (e.g., relocation details or training info) not tested here.  
- Section **y** might be required under other conditions (e.g., if `support_requested` = true), but this case does not test that scenario.  

**Conclusion:**  
The observed conditions confirm inclusion of **a**, **b**, and **f** under the given flags. Section **y** is excluded here due to `support_requested` = false. Other sections remain untested.
