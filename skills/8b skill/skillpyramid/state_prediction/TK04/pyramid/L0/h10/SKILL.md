---
name: state-prediction-tk04-h10
description: |
  Skill: Valve Behavior Based on Observed Trajectory
---

### Skill: Valve Behavior Based on Observed Trajectory

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** [0, +1, 0, 0]  
     - **Effect:** Increases tank B by 1, leaves A and C/D unchanged.  
     - **Evidence:** Observed in steps 2–4 of trajectory H10, where A < B (5 < 8, 5 < 9, 5 < 10) and B increased by 1 each time.

2. **Valve V2 (B and C):**
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta Vector:** [0, +1, +1, 0]  
     - **Effect:** Increases both B and C by 1, leaves A/D unchanged.  
     - **Evidence:** Observed in step 1 of trajectory H10, where B = C (7 = 7) and both increased by 1.

**Unresolved Cases:**
- **Valve V1 (HIGH or EQUAL comparisons):** No data exists to determine deltas for A > B or A = B.
- **Valve V2 (HIGH or LOW comparisons):** No data exists to determine deltas for B > C or B < C.
- **Valve V3 (C and D):** Not used in the trajectory; rules are unknown.

**Key Observations:**
- The trajectory H10 successfully achieved the goal by applying V1 repeatedly in LOW cases, leveraging the known delta for B increases.
- The rules are specific to the observed comparison cases and cannot generalize to untested scenarios. For example, opening V1 when A > B (HIGH) might have a different delta, but this is not confirmed. 

**Caveats:**
- This skill is limited to the conditions explicitly tested in trajectory H10. Other scenarios (e.g., V3 operations, different comparison cases) require further exploration.
