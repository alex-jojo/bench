

### Reusable Skill for Room Setup

**Supported Rules:**

1. **Always turn on devices `a` and `b`** regardless of booking attributes. These devices are consistently on in all successful cases and off in failed cases where the task failed (e.g., R02, R03).  
   - *Evidence:* All successful episodes (R01, R04, R05, R08, R09, R12, R13, R16, R17, R20) have `a` and `b` on in the final on-list. Failed cases with `a` or `b` off (e.g., R02, R03) suggest their absence correlates with failure.

2. **When `breakout_groups` is true, ensure device `f` is on.**  
   - *Evidence:* In R01, R04, R05, R13, R20 (all with `breakout_groups`: true), `f` is on in the final on-list. In R02 (also `breakout_groups`: true), `f` was turned on but the task failed, suggesting other factors were at play.

3. **When `remote_attendees` is true, ensure devices `d` and `e` are on.**  
   - *Evidence:* R05 (remote_attendees: true) includes `d` and `e` in the final on-list. R06 (remote_attendees: true, training: true) also includes `d` and `e`, but the task failed due to an extra device `x` being on.

4. **When `training` is true, ensure device `e` is on.**  
   - *Evidence:* R04 (training: true), R08 (training: true), R19 (training: true) all have `e` on in successful cases. However, R12 (training: true) successfully turned off `e`, indicating this rule may not apply universally (unresolved).

5. **When `large_meeting` is true, ensure device `d` is on.**  
   - *Evidence:* R04 (large_meeting: true) and R05 (large_meeting: true) include `d` in the final on-list. R15 (large_meeting: true) failed with `d` on, suggesting other factors may override this rule (unresolved).

**Unresolved Alternatives:**
- The role of `e` and `d` in cases with `training` or `large_meeting` is ambiguous. For example, R12 (training: true) successfully excluded `e`, and R15 (large_meeting: true) failed with `d` on. These suggest the rules may depend on combinations of attributes or additional constraints not captured in the data.

**Application:**
- Always prioritize turning on `a` and `b`. For other devices, apply the conditional rules based on `breakout_groups`, `remote_attendees`, `training`, and `large_meeting`, while acknowledging unresolved conflicts.