---
name: multi-select-mr10-r18
description: |
  Provisional Skill with breakout group delegation
---

### Provisional Skill

**Rule:** When `large_meeting` and `breakout_groups` are both true, device **d** must be turned **on**, and devices **c** and **e** must be turned **off**. Breakout group configuration for **a** and **b** is handled by a shared rule.

**Evidence for Inclusion:**  
- In trajectory **R18**, turning **d** on (from off) and **c**, **e** off (from on) earned rewards (1 for each), indicating these changes aligned with the target state.  
- The final on-list (`a`, `b`, `d`) included **d** (correctly on) but excluded **c** and **e** (correctly off).  

**Evidence for Exclusion:**  
- Devices **a** and **b** were left on in the final state. No reward was given for leaving them on, implying their state may not be governed by the current attributes (`large_meeting` and `breakout_groups`).  

**Unresolved Alternatives:**  
- The task failed despite meeting the above conditions, suggesting other attributes or devices might influence the setup. For example:  
  - Device **a** or **b** might require toggling based on untested attributes (e.g., `training` or `remote_attendees`).  
  - Additional devices (e.g., **f**, **g**) might be required for `large_meeting`/`breakout_groups` but were not addressed in this episode.  

**Applicability:**  
This rule applies specifically to scenarios where `large_meeting` and `breakout_groups` are both true. Other combinations of attributes (e.g., `training` or `remote_attendees`) are not tested here and may require separate rules.  

**Caveat:**  
A single example cannot establish an "always" rule. Further episodes with the same attributes are needed to confirm this pattern.

## Workflow
1. [reuse skill: breakout-groups-activate-a-b | when: breakout_groups is true | provides: ensures devices a and b are on]
2. Turn on device **d** if it is not already on.
3. Turn off device **c** if it is not already off.
4. Turn off device **e** if it is not already off.

## Constraints / Guardrails
- This rule applies **only** when `large_meeting` and `breakout_groups` are both true. 
- Delegates breakout group configuration for **a** and **b** to the `breakout-groups-activate-a-b` skill.
- Does not address other devices (e.g., **f**, **g**) which may have independent requirements.
