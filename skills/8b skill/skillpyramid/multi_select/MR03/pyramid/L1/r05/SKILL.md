---
name: multi-select-mr03-r05
description: |
  Provisional Skill: Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups
---

### Provisional Skill: Device Requirements for Large Meetings with Remote Attendees, Presentations, and Breakout Groups

**Supported Rule**:  
When the meeting is large (`large_meeting = true`), has remote attendees (`remote_attendees = true`), includes a presentation (`presentation = true`), and involves breakout groups (`breakout_groups = true`), the required devices are determined by attribute-specific triggers.

**Workflow**:  
[reuse skill: device-requirements-based-on-attribute-specific-triggers | when: large_meeting = true and remote_attendees = true and presentation = true and breakout_groups = true | provides: conditional device enablement]  
Enable devices according to the attribute-specific rules defined in the referenced skill.

**Observations**:  
- The trajectory enabled all six devices (`a`, `b`, `c`, `d`, `e`, `f`) and achieved a successful outcome (`task_success = true`).  
- **c**, **d**, **e**, and **f** align with direct attribute links (presentation, remote attendees, breakout groups).  
- **a** and **b** are enabled in this case but lack explicit attribute ties. Their inclusion may stem from the fixed setup policy for large meetings, though alternative explanations (e.g., lighting for visibility, signs for room status) remain plausible.  

**Unresolved Alternatives**:  
- **a** (Main lighting) and **b** (Door occupancy sign) could be required for large meetings regardless of other factors, but this is not explicitly stated in the policy.  
- **e** (Lectern amplification) might also be tied to `large_meeting = true` (for amplified sound in large spaces), though the primary evidence links it to the presentation.  

**Exclusion**:  
- **x** (Background music) and **y** (Decorative lights) are not enabled, and the outcome confirms their unnecessary status.  

**Note**: This rule applies to the specific conditions in this instance. A single example cannot establish a universal "always" or "never" rule. Other scenarios may require adjustments.  

**Cited Evidence**:  
- Trajectory `R05` steps (enabled `a`, `b`, `c`, `d`, `e`, `f`), successful outcome (`task_success = true`), and attribute values (`large_meeting = true`, `remote_attendees = true`, `presentation = true`, `breakout_groups = true`).
