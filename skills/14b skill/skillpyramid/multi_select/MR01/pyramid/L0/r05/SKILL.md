---
name: multi-select-mr01-r05
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `breakout_groups` is true, devices **d**, **e**, and **f** should be turned on.  

**Evidence:**  
- In trajectory **R05**, `breakout_groups` was true, and the successful setup required turning on devices **d**, **e**, and **f** (steps 2–4).  
- Device **c** was turned off (step 1), suggesting it may not be needed when `breakout_groups` is true.  

**Applicability:**  
- This rule applies to the current booking attributes (`breakout_groups`: true).  
- Other attributes (e.g., `remote_attendees`, `large_meeting`) were also true in this case but are not directly tied to the inclusion of **d**, **e**, or **f** in this example.  

**Unresolved Alternatives:**  
- **Untested possibilities:** Whether `large_meeting` or `remote_attendees` independently affect device states (e.g., if **a** or **b** are tied to remote attendance).  
- **Excluded possibilities:** No evidence rules out that **c** might be required in other scenarios with `breakout_groups` true (e.g., if additional devices are needed for larger groups).  

**Note:** A single example cannot establish an "always" or "never" rule. Further data is needed to confirm dependencies on other attributes.
