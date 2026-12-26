---
name: multi-select-mr11-r20
description: |
  Provisional Skill for Training Bookings
---

### Provisional Skill for Training Bookings

**Supported Rules:**
- **Video conferencing terminal (d)** is required when `remote_attendees` is true (observed in this episode, reward=1 for enabling d).
- **Main lighting (a)** is likely required for all bookings (reward=1 for enabling a, and it was included in the final on-list).
- **Door occupancy sign (b)** may be required for small groups or to indicate room availability (reward=1 for enabling b, and included in the final on-list).

**Excluded Possibilities:**
- **Background music (x)** is not required for training sessions with remote attendees (enabled in this episode but no reward, and the final outcome was a failure).
- **Lectern amplification (e)** is not required for this configuration (enabled but no reward, and the final outcome was a failure).

**Unresolved Cases:**
- **Shared whiteboard link (f)** was enabled but not rewarded, suggesting it may not be required for this specific configuration (training + remote attendees + no presentation). However, this cannot be ruled out definitively without further evidence.
- The failure in this episode may indicate missing or extra devices, but the exact required set remains unresolved due to the single-example limitation.

**Citations:**
- Reward=1 for enabling `a`, `b`, and `d` in trajectory R20.
- Final on-list included `a`, `b`, `d`, `e`, `f`, `x`, but task_success was false.
