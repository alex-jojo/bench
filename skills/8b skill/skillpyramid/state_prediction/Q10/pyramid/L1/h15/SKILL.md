---
name: state-prediction-q10-h15
description: |
  Skill: Applies key-specific rearrangement rules using shared position-case detection logic
---

[reuse skill: position-case-detection-and-rearrangement | when: determining card position cases | provides: position case detection and key-specific rearrangement]

#### **Supported Rules**  
1. **K1 (Color G):**  
   - **BOTH_LEFT**: Move both G cards to the right, maintaining their original order.  
     - Example: Step 6 (before: G96, G66 at positions 1–2 → after: G96, G66 at positions 2–3).  
   - **BOTH_RIGHT**: Move both G cards to the left, maintaining their original order.  
     - Example: Step 2 (before: G66, G96 at positions 5–6 → after: G66, G66 at positions 4–5).  
   - **SPLIT**: Move the left G card to the front, leaving the right G card in its position.  
     - Example: Step 4 (before: G66 at position 3, G96 at position 4 → after: G66 at position 1, G96 at position 4).  

2. **K3 (Color R):**  
   - **BOTH_LEFT**: Move both R cards to the front, maintaining their original order.  
     - Example: Step 3 (before: R57, R79 at positions 2–3 → after: R57, R79 at positions 1–2).  

#### **Unresolved Cases**  
- **K2 (BOTH_RIGHT)**: The trajectory does not include a case where both B cards are in the right half (positions 4–6). The step where this might occur (Step 5) shows no clear pattern for rearrangement.  
- **K1 (SPLIT)**: While the rule for SPLIT is partially observed, further testing would confirm if the left G card is always moved to the front or if additional conditions apply.  

#### **Observations**  
- The terminal reward is **0**, indicating the goal state was not reached within the budget.  
- All steps in the trajectory are valid, but the rearrangement rules for K2 (BOTH_RIGHT) remain untested.  
- The rules are consistent with the observed transitions, but alternative explanations (e.g., swaps or partial shifts) cannot be ruled out without additional data.  

#### **Applicability**  
These rules apply to the instance **Q10** and are based on the trajectory **H15**. They are valid for the recorded conditions but may not generalize to all possible card configurations.
