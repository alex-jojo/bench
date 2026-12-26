---
name: multi-select-mr03-r02
description: |
  Provisional Skill for Room Setup
---

### Provisional Skill for Room Setup

**Supported Rule:**  
When `remote_attendees` is **true**, **device x** should be **on**.  

**Observations:**  
- In trajectory **R02**, `remote_attendees` was **true**, and the user turned **device x** off (initially on). This action contributed to the **task failure**, suggesting that **device x** was required for the setup.  
- The final on-list excluded **x**, which may have been necessary for remote attendance (e.g., video conferencing, streaming, etc.).  

**Applicability:**  
This rule applies when `remote_attendees` is true. It is **not** yet confirmed for other attributes (e.g., `presentation`, `breakout_groups`) or combinations.  

**Unresolved Alternatives:**  
- **Untested Possibility:** Device **x** might also be required for `presentation` (true in this case), but this is not confirmed.  
- **Excluded Possibility:** Device **x** being **off** when `remote_attendees` is **true** is **ruled out** by the failure in R02.  

**Caveats:**  
- A single episode cannot establish an **always/never** rule. Further evidence is needed to confirm this provisional skill.  
- Alternative explanations (e.g., device **x** is unrelated to remote attendance) remain possible but are **contradicted** by the observed failure.  

**Cited Trajectory:** R02 (booking: `remote_attendees: true`, final on-list: `x` off, `task_success: false`).
