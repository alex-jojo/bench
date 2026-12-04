---
name: multi-select-mr05-r13
description: |
  Provisional Skill: Breakout Group Configuration
---

### Provisional Skill: Breakout Group Configuration

**Supported Rule:**  
When `breakout_groups` is **true**, devices **b, c, e** are turned **on**, and devices **d, y** are turned **off**. This aligns with the observed steps in **R13**, where `breakout_groups: true` correlated with activating these specific devices and deactivating others.

**Applicability:**  
This rule applies to the scenario where breakout groups are explicitly requested. The evidence from **R13** shows that turning on **b, c, e** and off **d, y** achieved a successful setup under these conditions.

**Unresolved Alternatives:**  
- **Untested Possibilities:** Other device configurations (e.g., different subsets of devices) might also satisfy `breakout_groups: true` in different contexts.  
- **Excluded Cases:** The evidence from **R13** rules out leaving **d** or **y** on during breakout groups, but this may not generalize to other bookings with different attributes (e.g., `training: false` or `remote_attendees: true`).  

**Caveat:**  
This rule is provisional and derived from a single episode. Further testing is required to confirm consistency across variations of `breakout_groups` and other attributes like `training` or `presentation`.
