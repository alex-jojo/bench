---
name: state-prediction-q04-h16
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**

1. **K1 (R) - BOTH_LEFT:**  
   When both red cards are in positions 1–3, pressing K1 swaps the **first and third elements** of the right half (positions 4–6).  
   - *Evidence:* Trajectory H16, step 2:  
     Before: `["R83","B23","R99","B98","G98","G27"]` → After: `["R83","B23","R99","G98","G27","B98"]`  
     (Swapped positions 4 and 6: `B98` ↔ `G27`).

2. **K2 (G) - SPLIT:**  
   When green cards are split (one in left, one in right), pressing K2 moves the **left green card to the end of the queue** and the **right green card to position 5**.  
   - *Evidence:* Trajectory H16, step 1:  
     Before: `["R83","B23","G27","R99","B98","G98"]` → After: `["R83","B23","R99","B98","G98","G27"]`  
     (Moved `G27` from position 3 to 6 and `G98` from 6 to 5).

3. **K3 (B) - SPLIT:**  
   When blue cards are split, pressing K3 moves the **right blue card to position 4** and swaps the **two green cards** in the right half.  
   - *Evidence:* Trajectory H16, step 3:  
     Before: `["R83","B23","R99","G98","G27","B98"]` → After: `["R83","B23","R99","B98","G27","G98"]`  
     (Moved `B98` from position 6 to 4 and swapped `G98` ↔ `G27` in positions 5 and 6).

**Unresolved Cases:**  
- No evidence for K1 when R cards are in BOTH_RIGHT or SPLIT.  
- No evidence for K2 when G cards are BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 when B cards are BOTH_LEFT or BOTH_RIGHT.  

**Note:** These rules are provisional and based on the observed trajectory. They may not apply universally without further testing.
