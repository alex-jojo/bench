---
name: state-prediction-q12-h01
description: |
  Skill: Rearrangement Rules Based on Color Position Cases
---

### Skill: Rearrangement Rules Based on Color Position Cases

**Supported Rules:**
1. **K3 (Red) - SPLIT Case:** When both Red cards are in split positions (one in left half, one in right half), the right Red card is moved to the left half.  
   - *Evidence:* In step 1, the Red cards were at positions 2 (left) and 5 (right). After pressing K3, the Red card at position 5 (R19) moved to position 4 (left half).  

2. **K1 (Blue) - BOTH_LEFT Case:** When both Blue cards are in the left half, the Blue cards remain in their positions, but the Red cards are swapped between their positions.  
   - *Evidence:* In step 2, the Blue cards were at positions 1 and 3 (both left). After pressing K1, the Red cards at positions 2 and 4 swapped places.  

3. **K2 (Green) - BOTH_RIGHT Case:** When both Green cards are in the right half, the left Green card is moved to the right half (to position 5).  
   - *Evidence:* In step 3, the Green cards were at positions 4 and 6 (both right). After pressing K2, the Green card at position 4 (G81) moved to position 5.  

**Applicability:**  
- These rules apply when the color positions match the specified cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- The same key and case always use the same rearrangement rule.  

**Unresolved Cases:**  
- **K1 (Blue) - SPLIT Case:** No observed example exists to determine the rearrangement rule for Blue cards in split positions.  
- **K2 (Green) - SPLIT Case:** No observed example exists to determine the rearrangement rule for Green cards in split positions.  
- **K3 (Red) - BOTH_LEFT/BOTH_RIGHT Cases:** No observed examples exist for these scenarios.  

**Caveats:**  
- The rules are derived from limited observations in the provided trajectory.  
- Other cases (e.g., K1 in SPLIT, K2 in SPLIT) remain untested and may require additional data.  

**Cited Observations:**  
- Trajectory H01, steps 1–3.
