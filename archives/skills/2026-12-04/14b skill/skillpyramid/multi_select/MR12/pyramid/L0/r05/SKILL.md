---
name: multi-select-mr12-r05
description: |
  Provisional Skill: Breakout Group Setup
---

### Provisional Skill: Breakout Group Setup

**Supported Rule**:  
When `breakout_groups` is **true**, devices **d** and **f** must be **on**. This is supported by the trajectory (ID: R05), where `breakout_groups: true` and the final on-list included **d** and **f** after they were explicitly turned on. The task succeeded only after these devices were activated.

**Applicability**:  
This rule applies to setups where attendees split into smaller groups. The inclusion of **d** and **f** likely corresponds to enabling additional screens or projectors for breakout sessions. The initial presence of **a** and **b** (which remained on) may align with requirements for remote attendees (`remote_attendees: true`), but this is not definitively confirmed here.

**Unresolved Alternatives**:  
- **Excluded Possibilities**: The trajectory rules out **c** being on in this context. It was explicitly turned off, suggesting **c** is not required when `breakout_groups: true`.  
- **Untested Possibilities**: Other attributes (e.g., `large_meeting: true`) may interact with device requirements, but no evidence is provided here. For example, it is unclear if **d** and **f** are also required for `large_meeting: true` alone.  
- **Alternative Explanations**: The activation of **d** and **f** could be influenced by multiple attributes (e.g., both `breakout_groups` and `remote_attendees`). Further testing is needed to isolate dependencies.

**Caveats**:  
This rule is provisional and derived from a single episode. It does not confirm whether **d** and **f** are *always* required for `breakout_groups: true` or if other configurations (e.g., `breakout_groups: true` with `remote_attendees: false`) might alter the device requirements.
