---
name: state-prediction-q11-h03
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K1 (R):** When the two R cards are split (one in positions 1–3, one in 4–6), **swap positions 1 and 3** (rotating the first three cards).  
  - *Observed in trajectory H03, step 1*: Initial queue `[G15, B51, R80, B55, R40, G53]` → after K1, `[R80, G15, B51, B55, R40, G53]`.

- **K2 (G):** When the two G cards are split, **swap positions 4 and 6**.  
  - *Observed in trajectory H03, step 2*: Initial queue `[R80, G15, B51, B55, R40, G53]` → after K2, `[R80, G15, B51, G53, R40, B55]`.

- **K3 (B):** When the two B cards are split, **swap positions 2 and 3**, and **swap positions 5 and 6**.  
  - *Observed in trajectory H03, step 3*: Initial queue `[R80, G15, B51, G53, R40, B55]` → after K3, `[R80, B51, G53, R40, B55, G15]`.

**Applicability:**
- These rules apply **only when the two cards of the inspected color are split** (one in positions 1–3, one in 4–6).  
- The same key and case (split) always use the same rearrangement rule.

**Unresolved Cases:**
- **BOTH_LEFT** and **BOTH_RIGHT** cases are **untested** in this trajectory. Their effects are unknown and require further exploration.  
- These rules are **provisional** based on a single example per key and case. They may not generalize to all instances without additional evidence.  

**Citations:**
- Trajectory H03: Steps 1–3 confirm the observed effects for K1, K2, and K3 in split cases.  
- No terminal reward was achieved, but intermediate steps align with the proposed rules.
