---
name: multi-select-mr08-r07
description: |
  Provisional Skill for Instance R07
---

### Provisional Skill for Instance R07

**Supported Rules:**
- **Enable video conferencing terminal (`d`)** when `remote_attendees` is true (observed reward +1 in step 2).
- **Enable door occupancy sign (`b`)** when `large_meeting` is true (observed reward +1 in step 3).
- **Enable main lighting (`a`)** when `large_meeting` is true (observed reward +1 in step 4).
- **Enable lectern amplification (`e`)** when `large_meeting` is true (observed reward +1 in step 6).

**Excluded Devices:**
- **Shared whiteboard link (`f`)** is **not required** in this case (observed reward 0 in step 1, and inclusion in the final on-list caused task failure).

**Unresolved Alternatives:**
- The inclusion of `e` (lectern amplification) for a non-training, non-presentation meeting remains unexplained by the given attributes. While its reward was +1, this may not align with typical expectations, suggesting a policy deviation from surface-level logic.
- The necessity of `a` (main lighting) is not explicitly tied to any attribute, but its inclusion was rewarded, implying it may be a universal requirement.

**Evidence:**
- Trajectory R07: Enabled `d` (reward +1), `b` (reward +1), `a` (reward +1), `e` (reward +1), but included `f` (reward 0) and `c` (reward 0), leading to task failure. The final on-list included `a, b, d, e, f`, but task success was false, indicating `f` was unnecessary.

**Conclusion:**
For `large_meeting` and `remote_attendees`, enable `a`, `b`, `d`, and `e`. Avoid `f` and `c` unless additional attributes (e.g., `presentation` or `training`) are present. The policy for `e` and `a` requires further clarification.
