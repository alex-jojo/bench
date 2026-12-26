---
name: multi-select-mr04-r15
description: |
  Configure devices for large training meetings using attribute-based rules
---

### Provisional Skill: Device Configuration for Large Training Meetings  
**Supported Rules:**  
1. **Large meetings (large_meeting=true) with training (training=true) require attribute-based device state determination.**  
   - Evidence: The shared logic in `set-device-states-by-attributes` handles critical device states like `a`, `b`, and `e` being on, while ensuring `x` is off for this scenario.  
   - Applicability: Valid when `large_meeting=true` and `training=true`.  

**Unresolved Alternatives:**  
- **Device d and f:** Their final on-state remains unexplained, but the shared skill's logic will handle these based on attribute combinations.  
- **Breakout groups (breakout_groups=false):** Unified configuration is assumed, but no explicit testing was performed.  

**Excluded Possibility:**  
- **Remote attendees (remote_attendees=false):** No remote tools are modified, as expected.  

**Caveat:** This skill delegates to `set-device-states-by-attributes` and applies only to the observed case. Further testing is needed for other attribute combinations.  

**Trajectory Reference:** R15 (steps 1–5, reward 0 on final `ready()` call).

[reuse skill: set-device-states-by-attributes | when: large_meeting=true and training=true | provides: attribute-based device state determination]
