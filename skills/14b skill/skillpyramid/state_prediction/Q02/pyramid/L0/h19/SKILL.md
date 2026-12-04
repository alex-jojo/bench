---
name: state-prediction-q02-h19
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Observed Rules:**  
- **K1 (B) - BOTH_LEFT:** Swaps positions 2 ↔ 5 (tested in H19 step 3).  
- **K2 (G) - SPLIT:** Swaps positions 3 ↔ 6 (tested in H19 step 2).  
- **K3 (R) - BOTH_RIGHT:** Swaps positions 1 ↔ 4 (tested in H19 step 1).  
- **K3 (R) - BOTH_LEFT:** Rotates positions 1→2→3→1 (tested in H19 step 4).  

**Unresolved Cases:**  
- **K1 (B) - SPLIT** and **K2 (G) - BOTH_LEFT/RIGH**T: No evidence from this trajectory.  
- **K3 (R) - SPLIT:** Not observed (cards of R are never split in this trajectory).  

**Applicability:**  
The rules apply strictly to the observed cases. Other configurations (e.g., K3 with split R cards) remain untested and cannot be ruled out.  

**Trajectory Evidence:**  
- H19 step 1: K3 (BOTH_RIGHT) swaps 1↔4.  
- H19 step 2: K2 (SPLIT) swaps 3↔6.  
- H19 step 3: K1 (BOTH_LEFT) swaps 2↔5.  
- H19 step 4: K3 (BOTH_LEFT) rotates 1→2→3→1.  

**Note:** A single example does not establish universal rules; alternative explanations for untested cases are possible.
