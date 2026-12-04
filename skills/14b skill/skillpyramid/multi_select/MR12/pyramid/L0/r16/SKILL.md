---
name: multi-select-mr12-r16
description: |
  Provisional Skill for Room Setup (Instance R16)
---

### Provisional Skill for Room Setup (Instance R16)

**Supported Rule**:  
When `presentation` is **true** and `remote_attendees` is **true**, devices **a, b, c, and d** must be **on**, while devices **f and x** must be **off**. This configuration was successful in this episode (task_success: true) and aligns with the booking attributes:  
- `presentation`: true  
- `remote_attendees`: true  
- `training`, `large_meeting`, `breakout_groups`: false  

**Evidence for Inclusion**:  
- Final on-list: `["a", "b", "c", "d"]` (devices f and x were explicitly turned off).  
- Reward points were earned for toggling a, b, c, and f/x, confirming these were initially incorrect states.  
- The `ready()` call succeeded only after this configuration.  

**Untested Possibilities**:  
- Whether this rule applies to other combinations of attributes (e.g., `presentation` true with `remote_attendees` false).  
- Whether devices a–d are universally required for all presentations with remote attendees (this is a single example).  

**Unresolved Alternatives**:  
- The role of devices a–d/x/f is not explicitly defined in the catalog. Alternative explanations (e.g., device f/x being unrelated to remote access) are possible but not ruled out by this data.  

**Applicability**:  
This rule applies **only** to the observed conditions (`presentation` true, `remote_attendees` true). Other attributes (training, large_meeting, breakout_groups) were false here and may influence setups in other episodes.  

**Citations**:  
- Trajectory R16: Final on-list `["a", "b", "c", "d"]`, steps toggling f/x off, and task_success: true.  
- Reward points for toggling a, b, c, f, x confirm these were initially incorrect states.  

**Note**: This is a provisional rule. Further data is needed to confirm universality or exclusivity.
