---
name: state-prediction-q03-h10
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position
---

### Skill: Rearrangement Rules for Keys Based on Color and Position

**Supported Rules:**

1. **Key K3 (Color B):**
   - **Case: BOTH_RIGHT** (both B cards in positions 4–6)  
     *Rule:* Move the left B card to position 2; the right B card remains unchanged.  
     *Evidence:* Trajectory H10, Step 1: Before `["G55","G47","R13","B59","R14","B64"]` → After `["G55","B59","R13","G47","R14","B64"]` (B59 moves from position 4 to 2).

2. **Key K1 (Color G):**
   - **Case: SPLIT** (one G card in left half, one in right half)  
     *Rule:* Move the left G card to position 3; the right G card remains unchanged.  
     *Evidence:* Trajectory H10, Step 2: Before `["G55","B59","R13","G47","R14","B64"]` → After `["R13","B59","G55","G47","R14","B64"]` (G55 moves from position 1 to 3).

3. **Key K2 (Color R):**
   - **Case: SPLIT** (one R card in left half, one in right half)  
     *Rule:* Move the left R card to the next position in the left half (incrementally).  
     *Evidence:* Trajectory H10, Steps 3–4:  
     - Step 3: Before `["R13","B59","G55","G47","R14","B64"]` → After `["G55","R13","B59","G47","R14","B64"]` (R13 moves from position 1 to 2).  
     - Step 4: Before `["G55","R13","B59","G47","R14","B64"]` → After `["B59","G55","R13","G47","R14","B64"]` (R13 moves from position 2 to 3).

**Unresolved Cases:**
- **BOTH_LEFT** (both cards of a color in positions 1–3): No evidence in the trajectory to determine rules for this case for any key.  
- **Other SPLIT scenarios**: For example, if the left card is in the right half (unlikely per the SPLIT definition).  

**Notes:**  
- Rules apply only to the observed cases. Untested scenarios (e.g., BOTH_LEFT) may behave differently.  
- The terminal reward (reward: 0) indicates the goal was not achieved within the budget, but individual steps may still be correct.
