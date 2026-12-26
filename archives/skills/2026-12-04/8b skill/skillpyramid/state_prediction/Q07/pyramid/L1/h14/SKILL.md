---
name: state-prediction-q07-h14
description: |
  Card Rearrangement Rules for Key Presses with Case Handling
---

### Skill: Card Rearrangement Rules for Key Presses with Case Handling

**Supported Rules:**

1. **K2 (R) - BOTH_LEFT (positions 1-3):**  
   - **Rule:** Swap the first and fifth elements.  
   - **Applicability:** When both R cards are in positions 1–3.  
   - **Evidence:** Trajectory H14, Step 1. Initial state: R cards at positions 2 and 3. After pressing K2, the first element (G16) is swapped with the fifth (B80).  

2. **K1 (B) - SPLIT (one in each half):**  
   - **Rule:** Swap the fifth and sixth elements.  
   - **Applicability:** When B cards are split (one in 1–3, one in 4–6).  
   - **Evidence:** Trajectory H14, Step 2. Initial state: B cards at positions 1 and 6. After pressing K1, the fifth (G16) and sixth (B91) elements are swapped.  

3. **K3 (G) - SPLIT (one in each half):**  
   - **Rule:** Move the left G to the sixth position and the right G to the fifth.  
   - **Applicability:** When G cards are split (one in 1–3, one in 4–6).  
   - **Evidence:** Trajectory H14, Step 3. Initial state: G cards at positions 3 and 4. After pressing K3, the left G (position 3) moves to 6, and the right G (position 4) moves to 5.  

4. **K3 (G) - BOTH_RIGHT (positions 4–6):**  
   - **Rule:** Move the left G (position 4) to the fifth position.  
   - **Applicability:** When both G cards are in positions 4–6.  
   - **Evidence:** Trajectory H14, Step 4. Initial state: G cards at positions 4 and 6. After pressing K3, the left G (position 4) moves to 5.  

**Unresolved Cases:**  
- **K1 (B) - BOTH_LEFT/BOTH_RIGHT:** No evidence in H14.  
- **K3 (G) - BOTH_LEFT:** No evidence in H14.  
- **K2 (R) - SPLIT:** No evidence in H14.  

**Note:** The terminal reward of 0 indicates the goal state was not achieved within the budget, but intermediate steps may contain valid rearrangements. This skill applies to the observed cases in H14 and should be tested against new scenarios.

[reuse skill: color-position-case-handling | when: before pressing a key | provides: determine case and apply transformation]
