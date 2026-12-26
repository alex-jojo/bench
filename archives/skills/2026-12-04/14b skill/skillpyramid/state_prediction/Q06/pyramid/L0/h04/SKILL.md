---
name: state-prediction-q06-h04
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules:**
1. **K3 (R) - BOTH_LEFT**: When both red cards are in the left half (positions 1-3), pressing K3 swaps the first card with the fifth card.  
   - *Evidence*: Trajectory H04, step 5: Before `["R34","B42","R28","G71","B62","G77"]` → After `["B62","B42","R28","G71","R34","G77"]`.  
   - *Applicability*: Confirmed for this case.  

2. **K1 (G) - BOTH_LEFT**: When both green cards are in the left half, pressing K1 swaps their positions and moves the second green to the end.  
   - *Evidence*: Trajectory H04, step 2: Before `["R34","G71","G77","R28","B42","B62"]` → After `["R34","G77","R28","B42","B62","G71"]`.  
   - *Applicability*: Tentative; only one example supports this.  

**Unresolved Cases:**
- **K2 (B)**: No consistent rule identified for any case (BOTH_LEFT, SPLIT, BOTH_RIGHT).  
  - *Example*: In H04, step 1 (SPLIT) and step 8 (SPLIT) show inconsistent movement of blue cards.  
  - *Possibility*: May involve swapping or shifting, but insufficient data to confirm.  

**Untested Possibilities:**
- **K1 (G) - BOTH_RIGHT/SPLIT**: No observations for these cases in this trajectory.  
- **K2 (B) - BOTH_LEFT/BOTH_RIGHT**: No steps where blue cards were both in the left or right halves.  
- **K3 (R) - SPLIT/BOTH_RIGHT**: Only one case tested (BOTH_LEFT); behavior in other cases unknown.  

**Conclusion:**  
Use K3 to swap first and fifth cards when reds are in the left. For K1, test the proposed rule with additional steps. K2 requires further observation to determine its behavior.
