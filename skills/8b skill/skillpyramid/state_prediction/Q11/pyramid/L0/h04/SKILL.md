---
name: state-prediction-q11-h04
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q11
---

### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q11

**Supported Rules:**
- **K2 (G):**  
  - *BOTH_LEFT or BOTH_RIGHT:* Swap the two G cards.  
  - *SPLIT:* Swap the two R cards.  
- **K3 (B):**  
  - *BOTH_LEFT:* Move the two B cards to the right half (positions 4–6).  
  - *BOTH_RIGHT:* Swap the two B cards.  
- **K1 (R):**  
  - *BOTH_RIGHT:* Move the leftmost R card to the front (position 1).  

**Applicability and Observations:**
- **K2 (G) in SPLIT (H04, Step 1):** The G cards were in positions 3 and 5 (split). Pressing K2 swapped the R cards (positions 4 and 6), suggesting the rule may involve swapping the color's complement (R) in split cases.  
- **K3 (B) in BOTH_LEFT (H04, Step 2):** The B cards were in positions 1 and 2. Pressing K3 moved B81 to position 4, indicating a rule to shift both B cards to the right half.  
- **K1 (R) in BOTH_RIGHT (H04, Step 7):** The R cards were in positions 3 and 4. Pressing K1 moved R51 to position 1, implying a rule to prioritize the leftmost R card in the right half.  

**Unresolved Cases:**
- **K2 (G) in SPLIT:** The observed effect (swapping R cards) may not generalize; further testing is required.  
- **K3 (B) in SPLIT:** No evidence in this trajectory, so rules for split cases remain untested.  
- **K1 (R) in SPLIT:** No evidence in this trajectory, so rules for split cases remain untested.  

**Evidence Basis:**  
- Trajectory H04 demonstrates key effects through steps, with the final state matching the goal.  
- Unchanged queues and intermediate transitions (e.g., swapping R cards during K2 presses) provide indirect evidence for rules.  

**Note:** This skill is provisional and applies only to the observed cases in this instance. Alternative explanations (e.g., color-complement interactions) may exist but are not ruled out by the current data.
