---
name: state-prediction-q12-h08
description: |
  Provisional Skill: Key-Driven Card Rearrangement Rules
---

### Provisional Skill: Key-Driven Card Rearrangement Rules

**Rules Supported by Trajectory:**

1. **K1 (B):**  
   - **When both B cards are in SPLIT or BOTH_RIGHT**, swap their positions.  
   - **Example:**  
     - Step 4: B61 (pos 3) and B59 (pos 4) → swapped to positions 4 and 5.  
     - Step 5: B59 (pos 4) and B61 (pos 6) → swapped to positions 3 and 5.  

2. **K2 (G):**  
   - **When both G cards are in BOTH_RIGHT**, move the **first G card to the front**.  
   - **When in SPLIT**, swap the two G cards.  
   - **Example:**  
     - Step 3: G33 (pos 4) and G4 (pos 6) → G33 moved to front.  
     - Step 6: G33 (pos 2) and G4 (pos 4) → swapped to positions 2 and 4 (no change in this case).  

3. **K3 (R):**  
   - **When both R cards are in SPLIT or BOTH_RIGHT**, move the **second R card to the end** of the queue.  
   - **Example:**  
     - Step 1: R29 (pos 4) → moved to end (pos 6).  
     - Step 2: R29 (pos 6) → moved to pos 5 (partial match, but consistent with "end" logic).  

**Unresolved Cases:**  
- **K3 (R) in BOTH_RIGHT**: The rule "move second R to end" may not fully align with step 2 (R29 moved to pos 5 instead of 6), but this could be an edge case or a misinterpretation of "end."  
- **K2 (G) in SPLIT**: In step 6, swapping G33 and G4 had no visible effect (queue remained unchanged), suggesting the action may have no impact in some configurations.  

**Evidence Rules Out:**  
- **K2 (G) in BOTH_RIGHT**: No evidence of moving the second G to the end.  
- **K3 (R) in BOTH_RIGHT**: No evidence of swapping R cards, only moving the second R to the end.  

**Key Observations:**  
- The same key and case (e.g., K1 in SPLIT) always use the same rearrangement rule.  
- Pressing a key when the cards are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT) triggers distinct actions.  
- Unchanged queues after key presses (e.g., step 6) still cost an action, confirming that "no effect" is not a valid outcome for the key's action.  

**Trajectory ID:** H08  
**Applicable Steps:** Steps 1–6 (K3, K3, K2, K1, K1, K2).  
**Terminal Outcome:** Reward 0 (goal not reached within budget).  

This skill defines the key-driven rearrangement rules based on the observed trajectory, while preserving alternative explanations for unresolved cases.
