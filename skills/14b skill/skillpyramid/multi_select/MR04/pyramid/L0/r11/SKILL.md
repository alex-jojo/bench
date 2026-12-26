---
name: multi-select-mr04-r11
description: |
  Provisional Skill for Instance R11
---

### Provisional Skill for Instance R11

**Supported Rules:**  
- **Main lighting (a)** is required for large meetings (`large_meeting: true`).  
- **Door occupancy sign (b)** is required for large groups to indicate room occupancy.  
- **Lectern amplification (e)** is required when a presentation is planned (`presentation: true`).  
- **Video conferencing terminal (d)** is **not required** when `remote_attendees: false` (all in-person).  
- **Shared whiteboard link (f)** is **not required** unless explicitly mentioned in the request (not stated here).  

**Observations from R11:**  
- Enabled `d` (video conferencing) despite `remote_attendees: false` → **incorrect inclusion**.  
- Enabled `f` (shared whiteboard) without explicit request → **untested possibility** (may be optional).  
- Enabled `x` (background music) → **untested possibility** (no evidence for necessity).  
- Correctly enabled `a`, `b`, `e` (lighting, occupancy sign, amplification).  

**Unresolved Cases:**  
- Whether `f` or `x` are ever required for presentations or large meetings (no evidence to rule out).  
- Whether `c` (projector) is required for presentations (not tested here).  

**Excluded Possibilities:**  
- `d` (video conferencing) is **not required** when `remote_attendees: false` (confirmed by failure to exclude it in R11).  

**Applicability:**  
This rule applies to scenarios with `presentation: true`, `large_meeting: true`, and `remote_attendees: false`. Alternative explanations (e.g., `f` or `x` being required) remain plausible but untested.
