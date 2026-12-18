---
name: multi-select-mr03-r18
description: |
  Skill: Device Selection for Large Meetings with Breakout Groups using shared rules
---

### Skill: Device Selection for Large Meetings with Breakout Groups using shared rules

**Supported Rules:**  
- **Reuses shared logic:** Device requirements are governed by the `device-requirements-based-on-attribute-specific-triggers` skill, which handles all conditional and mandatory device rules.  
- **Applicability:** Applies to large meetings (`large_meeting = true`) with breakout groups (`breakout_groups = true`).  

**Evidence:**  
- **Enabled Devices:** `a`, `b`, `f` (trajectory steps).  
- **Rewards:** No unnecessary devices enabled, aligning with shared skill constraints.  
- **Outcome:** Task succeeded with minimal, justified devices.  

**Unresolved Cases:**  
- **Decorative Lights (`y`):** Explicitly excluded to avoid policy deviations.  
- **Lectern Amplification (`e`):** Removed as it lacks attribute justification.  

**Applicability:**  
This rule set applies to large meetings (`large_meeting = true`) with breakout groups (`breakout_groups = true`), delegating device logic to the shared skill.  

**Trajectory Reference:** R18 (steps 1–7, outcome).

[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting = true and breakout_groups = true | provides: attribute-driven device configuration]
