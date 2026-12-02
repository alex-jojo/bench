---
name: multi-select-mr09-r09
description: |
  Skill: Room Setup for Large Meetings with Presentation
---

### Skill: Room Setup for Large Meetings with Presentation  
**Rules:**  
- **If** `presentation` is true **and** `large_meeting` is true, **turn on** devices `a`, `b`, and `c`.  
- [reuse skill: device-x-off-breakout-groups | when: breakout_groups is true | provides: ensures device x is off]  
- **Other devices** (not explicitly mentioned) should be off unless required by other attributes.  

**Evidence from Trajectory R09:**  
- The booking attributes (`presentation: true`, `large_meeting: true`) aligned with the final on-list (`a`, `b`, `c`).  
- The policy’s two-attribute rule was satisfied for `a` (presentation), `b` (presentation), and `c` (large_meeting).  

**Unresolved Alternatives:**  
- Could `d` or `x` be required under different attribute combinations (e.g., `remote_attendees: true`)?  
- Might `c` be tied to `training` instead of `large_meeting`?  

**Note:** This skill applies to the specific case in R09. A single example cannot confirm general rules. Other configurations may exist depending on untested attributes.
