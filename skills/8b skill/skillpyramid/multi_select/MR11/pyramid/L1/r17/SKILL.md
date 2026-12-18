---
name: multi-select-mr11-r17
description: |
  Skill: Device Enablement for Large In-Person Presentations with Reuse
---

### Skill: Device Enablement for Large In-Person Presentations with Reuse  
**Rules:**  
- [reuse skill: device-enablement-by-attribute | when: large_meeting = true and presentation = true | provides: attribute-based device activation]  
- **Excluded:** Video conferencing terminal (`d`) **only if** `remote_attendees = false`.  
- **Conditional:** Door occupancy sign (`b`) **only if** `breakout_groups = true`.  

**Applicability:**  
This rule set applies to **large meetings** (`large_meeting = true`) with **presentations** (`presentation = true`), **no remote attendees** (`remote_attendees = false`), **no training** (`training = false`), and **no breakout groups** (`breakout_groups = false`).  

**Unresolved Alternatives:**  
- The **door occupancy sign (`b`)** was enabled in the trajectory but not explicitly required by the attributes. Its inclusion may depend on unobserved policies (e.g., venue-specific rules for large groups).  
- The **video conferencing terminal (`d`)** was enabled despite `remote_attendees = false`, suggesting a potential policy conflict or untested scenario.  

**Evidence:**  
- `a`, `c`, `e`, and `f` were rewarded as required (rewards ≥ 1).  
- `d` and `b` were rewarded but later found unnecessary (task failed due to extra devices).  
- The final on-list included `d` and `b`, which were not part of the correct configuration.  

**Trajectory Reference:**  
- **R17** shows `d` and `b` were mistakenly enabled, while `a`, `c`, `e`, and `f` were correct. The failure confirms `d` is excluded and `b` is optional.  

**Note:** This skill delegates device activation to `device-enablement-by-attribute` for consistency with shared logic, while retaining context-specific exclusions and conditionals.
