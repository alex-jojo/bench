---
name: state-prediction-q06-h19
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
1. **K2 (inspects B) - SPLIT (cards in both halves):**  
   - **Action:** Move the first card to the end of the queue.  
   - **Evidence:**  
     - Trajectory H19, Step 1: `["R17","G5","B53","R26","B51","G4"]` → `["G5","B53","R26","B51","G4","R17"]` (R17 moved to end).  
     - Trajectory H19, Step 2: `["G5","B53","R26","B51","G4","R17"]` → `["B53","R26","B51","G4","R17","G5"]` (G5 moved to end).  

2. **K1 (inspects G) - BOTH_RIGHT (both G cards in positions 4–6):**  
   - **Action:** Rotate the first three cards left by two steps (positions 1–3: `[a, b, c]` → `[c, a, b]`).  
   - **Evidence:**  
     - Trajectory H19, Step 3: `["B53","R26","B51","G4","R17","G5"]` → `["B51","B53","R26","G4","R17","G5"]` (B53 and B51 swapped with B51 moving to front).  

3. **K3 (inspects R) - SPLIT (cards in both halves):**  
   - **Action:** Move the last card to the front.  
   - **Evidence:**  
     - Trajectory H19, Step 4: `["B51","B53","R26","G4","R17","G5"]` → `["G5","B51","B53","R26","G4","R17"]` (G5 moved to front).  

4. **K3 (inspects R) - BOTH_RIGHT (both R cards in positions 4–6):**  
   - **Action:** Rotate the second half (positions 4–6) left by one step (e.g., `[a, b, c]` → `[b, c, a]`).  
   - **Evidence:**  
     - Trajectory H19, Step 5: `["G5","B51","B53","R26","G4","R17"]` → `["G5","B51","B53","G4","R17","R26"]` (R26 moved to end).  
     - Trajectory H19, Step 6: `["G5","B51","B53","G4","R17","R26"]` → `["G5","B51","B53","R17","R26","G4"]` (G4 moved to end).  

**Unresolved Cases:**  
- **K1 (G) - BOTH_LEFT or SPLIT:** Not observed in this trajectory.  
- **K2 (B) - BOTH_LEFT or BOTH_RIGHT:** Not tested here.  
- **K3 (R) - BOTH_LEFT:** Not observed.  

**Applicability:**  
Apply the above rules based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's cards. Unobserved branches remain untested.
