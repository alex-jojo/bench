---
name: state-prediction-q02-h13
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Observed Rules:**

- **K2 (G):**  
  - **BOTH_LEFT (G cards in positions 1–3):** Rotates positions 2–6 left by one.  
    *Example:* Trajectory H13, step 3: `[R84, G64, G98, B96, R30, B65]` → `[R84, G98, B96, R30, B65, G64]`.  
  - **SPLIT (G cards in left and right halves):** Swaps positions 3 and 6.  
    *Example:* Trajectory H13, step 2: `[R84, G64, B65, G98, B96, R30]` → `[R84, G64, B65, B96, R30, G98]`.  

- **K3 (R):**  
  - **SPLIT (R cards in left and right halves):** Rotates the right half (positions 4–6) left by one.  
    *Examples:* Trajectory H13, steps 1–2: `[R84, G64, B65, R30, G98, B96]` → `[R84, G64, B65, G98, B96, R30]` → `[R84, G64, B65, B96, R30, G98]`.  
  - **Unconfirmed Case:** In step 6, pressing K3 with R cards split ([R84, G98, G64, B65, B96, R30]) leaves the queue unchanged, contradicting the rotation rule. This may reflect an untested edge case or a transient state.  

**Unresolved Cases:**  
- **K1 (B):** No observed actions in this trajectory.  
- **K3 (R):** The final step (step 6) violates the rotation rule, suggesting potential exceptions or missing conditions.  

**Application Guidelines:**  
Use K2 to manipulate G cards based on their split/BOTH_LEFT status. Use K3 to rotate the right half when R cards are split, but verify in new scenarios due to step 6’s inconsistency.  

**Cited Trajectory:** H13 (steps 1–6).
