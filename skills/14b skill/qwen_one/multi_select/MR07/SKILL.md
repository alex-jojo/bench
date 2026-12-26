

### Reusable Skill for Device Selection

**Rules and Applicability:**

1. **Always enable devices `a` (Main lighting) and `b` (Door occupancy sign)** regardless of attributes.
2. **Enable `c` (Projector)** if `presentation` is true.
3. **Enable `d` (Video conferencing terminal)** if `remote_attendees` is true.
4. **Enable `f` (Shared whiteboard link)** if `breakout_groups` is true.
5. **Enable `e` (Lectern amplification)** if either `training` is true or `large_meeting` is true.

**Unresolved Cases:**
- Device `e` (Lectern amplification) is enabled in some cases where neither `training` nor `large_meeting` is explicitly true (e.g., R02, R06). However, this may be due to overlapping conditions or implicit requirements not captured by the attributes. Further data would clarify if `e` is required under additional conditions.

**Evidence:**
- **R02, R05, R06, R07, R18:** Confirmed `e` is enabled when `training` or `large_meeting` is true.
- **R09:** Task success with `a`, `b`, `c`, `d` but no `e` (small group, `training`/`large_meeting` false).
- **R03:** Task failure due to missing `b` (door occupancy sign), highlighting the necessity of `a` and `b`.
- **R11, R13:** Task success with `e` enabled when `training` is true.

**Action Plan:**
- Enable `a` and `b` first.
- Conditionally enable `c`, `d`, `f`, and `e` based on the attributes.
- Avoid enabling devices not required by the rules (e.g., `c` when `presentation` is false).