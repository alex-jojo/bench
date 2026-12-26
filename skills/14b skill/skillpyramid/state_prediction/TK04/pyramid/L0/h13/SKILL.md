---
name: state-prediction-tk04-h13
description: |
  Skill: Valve Action Rules from Observed Trajectory
---

### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
- **V1 (A-B valve):**  
  - When **A is LOW** (A < B), opening V1 increases B by 1.  
    *Evidence: Steps 2–4 (H13) show B increases by 1 each time A=2 < B=8/9/10/11.*  

- **V2 (B-C valve):**  
  - When **B and C are EQUAL** (B = C), opening V2 increases B and C by 1.  
    *Evidence: Step 1 (H13) transitions [2,7,7,2] → [2,8,8,2] (B=C=7 → B=C=8).*  
  - When **B is HIGH** (B > C), opening V2 increases A and C by 1, decreases B by 1.  
    *Evidence: Step 5 (H13) transitions [2,11,8,2] → [3,10,9,2] (B=11 > C=8 → A=3, B=10, C=9).*  

**Unresolved Cases:**  
- **V2 when B is LOW** (B < C): No observed evidence (trajectory never tests this scenario).  
- **V3 (C-D valve):** No actions involving V3 in this trajectory; rules for V3 are untested.  

**Applicability:**  
- The rules apply **only to the observed comparison cases** (V1: A< B; V2: B=C or B> C).  
- Other scenarios (e.g., V2 with B < C) remain unverified and may follow different rules.  

**Trajectory Reference:**  
- **H13** demonstrates these rules in steps 1–6, but the budget was exhausted before reaching the goal.
