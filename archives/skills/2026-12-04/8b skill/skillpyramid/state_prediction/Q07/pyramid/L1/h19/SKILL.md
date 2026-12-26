---
name: state-prediction-q07-h19
description: |
  Skill: Color-Specific Rearrangement Rules for K2 and K3 with case delegation
---

### Skill: Color-Specific Rearrangement Rules for K2 and K3  
**Applicability:**  
- **K2 (R):**  
  - **Both in right half:** Swap R cards with B cards in the left half (e.g., move B51 from position 2 to 5).  
  - **Both in left half:** Swap R cards with B cards in the right half (e.g., move B61 from position 5 to 4).  
- **K3 (G):**  
  - **Split (one G in first half, one in second):** Move the right G to the first half (e.g., from position 6 to 3).  
  - **Both in right half:** Move both G cards left by one position (e.g., from positions 5 and 6 to 4 and 5).  
  - **Both in left half:** Swap G cards and move the right G to the second half (e.g., from positions 1 and 2 to 1 and 6).  

**Unresolved Cases:**  
- **Split cases for K2 and K3:** Untested. For example, if K2 (R) has one R in each half, the rearrangement rule is unknown.  

**Evidence:**  
- Trajectory **H19** shows K3 and K2 effects across split, both-left, and both-right scenarios. The final goal was achieved using these rules.  

## Workflow
1. [reuse skill: color-position-case-handling | when: determining card position cases | provides: case classification]
2. Based on the case (BOTH_LEFT, BOTH_RIGHT, SPLIT) and the key's color (K2: R, K3: G), apply the specific transformation rules for the key.

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.
- Does not handle untested cases (e.g., K2 in BOTH_LEFT) without additional evidence.
