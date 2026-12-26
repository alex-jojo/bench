---
name: state-prediction-q10-h04
description: |
  Skill: Rearrangement Rules for Q10
---

### Skill: Rearrangement Rules for Q10

**Observed Rules:**

1. **K2 (B) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Swap the second blue card (position 3) with position 5.  
   - **Evidence:** Trajectory H04, step 1: Blue cards at positions 2 and 3 → after K2, B76 (pos 3) moves to 5, G44 (pos 5) moves to 3.  

2. **K2 (B) - SPLIT (one in 1-3, one in 4-6):**  
   - **Action:** No change.  
   - **Evidence:** Trajectory H04, step 5: Blue cards at positions 1 and 5 (split) → K2 press leaves queue unchanged.  

3. **K1 (G) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Swap positions 1 and 3.  
   - **Evidence:** Trajectory H04, step 2: Green cards at positions 3 and 6 (split, not applicable). Step 4: Green cards at positions 2 and 6 (split, not applicable). No confirmed BOTH_LEFT case for K1 in this trajectory.  

4. **K3 (R) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Shift both red cards right by one position (positions 3→4, 4→5).  
   - **Evidence:** Trajectory H04, step 3: Red cards at positions 3 and 4 (BOTH_LEFT) → after K3, R44 (pos 3) moves to 4, R89 (pos 4) moves to 5.  

5. **K3 (R) - SPLIT (positions 1 and 4):**  
   - **Action:** Swap first red card (position 1) with position 5, and second red card (position 4) with position 3.  
   - **Evidence:** Trajectory H04, step 7: Red cards at positions 1 and 4 (split) → after K3, R89 (pos 1) moves to 2, R44 (pos 4) moves to 5; B76 (pos 5) moves to 1, B66 (pos 3) moves to 4.  

**Unresolved Cases:**  
- **K1 (G) - BOTH_LEFT/SPLIT:** No confirmed examples in H04.  
- **K1 (G) - SPLIT:** Inconsistent effects observed (e.g., step 4 swaps positions 1-3; step 6 swaps positions 1-5 and 3-5).  

**Application:**  
Use the confirmed rules for K2 (BOTH_LEFT/SPLIT) and K3 (BOTH_LEFT/SPLIT). For K1, prioritize testing BOTH_LEFT scenarios to validate the rule.
