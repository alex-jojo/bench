---
name: multi-select-mr12-r01
description: |
  Provisional Skill for Breakout Groups Setup
---

### Provisional Skill for Breakout Groups Setup

**Supported Rule:**  
When `breakout_groups` is true, devices **d** and **x** must be turned off, and device **f** must be turned on. This is inferred from the successful setup in trajectory **R01**, where these changes were made to achieve the target state (`on`: ["a", "b", "f"]). The initial state included **d** and **x** as on, which were corrected during the episode.

**Applicability:**  
This rule applies specifically to scenarios where `breakout_groups` is true and other attributes (presentation, remote_attendees, training, large_meeting) are false, as in **R01**. It aligns with the policy that device states may depend on up to two attributes, though only `breakout_groups` was active here.

**Unresolved Alternatives:**  
- **Untested Possibilities:** Other combinations of attributes (e.g., `breakout_groups` + `large_meeting`) might require different device configurations.  
- **Excluded Cases:** The evidence rules out configurations where **d** or **x** remain on when `breakout_groups` is true, or where **f** is off in such scenarios.  

**Caveat:**  
This rule is provisional and derived from a single example. Further data is needed to confirm if it generalizes to all `breakout_groups`-enabled setups. Alternative explanations (e.g., device **f** being a general "breakout" toggle) remain plausible.  

**Trajectory Evidence:**  
- **R01** confirms that turning off **d**, **x** and turning on **f** was necessary for success when `breakout_groups` was true.  
- The initial incorrect state (`d`, `x` on) and the reward-earning steps support this conclusion.
