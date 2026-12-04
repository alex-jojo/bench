---
name: multi-select-mr05-r15
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `remote_attendees` is true, device **x** must be on.  
**Applicability:** Confirmed in this episode (ID: R15) where `remote_attendees` was true, and turning **x** off led to task failure despite other devices being set as required.  
**Evidence:**  
- The initial state had **x** on, but it was turned off during the episode.  
- The final on-list excluded **x**, and the task failed, suggesting **x** was required for the setup under `remote_attendees`.  
- No other device toggles were rewarded after this step, implying the failure stemmed from **x** being off.  

**Unresolved Alternatives:**  
- It is unclear whether other devices (e.g., **g**, **h**) might also be required for this configuration.  
- The policy might involve interactions between multiple attributes (e.g., `presentation` and `training`), but this episode does not test those combinations.  

**Excluded Possibilities:**  
- The evidence rules out **x** being optional when `remote_attendees` is true, as its deactivation directly caused failure.  
- A scenario where **x** should be off under `remote_attendees` is not supported by this episode.  

**Note:** A single episode cannot confirm an "always" rule. Further testing is needed to validate this skill across other bookings with `remote_attendees` true.
