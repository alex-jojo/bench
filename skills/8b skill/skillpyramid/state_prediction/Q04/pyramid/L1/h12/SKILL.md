---
name: state-prediction-q04-h12
description: |
  Skill: Key Press Swaps Inspected Color Cards with Split Case Handling
---

### Skill: Key Press Swaps Inspected Color Cards with Split Case Handling

**Rules:**  
- **Pressing a key swaps the two cards of the inspected color** using the following logic:  
  - **BOTH_LEFT or BOTH_RIGHT:** Swap the two cards within their respective half (positions 1–3 or 4–6).  
  - **SPLIT:** [reuse skill: split-case-right-to-left | when: split configuration | provides: SPLIT case rearrangement] to move the right card to the left half.  
- **Applicability:** Applies to all color configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

**Evidence from Trajectory H12:**  
1. **K2 (G):** Swapped G cards from positions 5–6 to 1–6 (step 1).  
2. **K2 (G):** Swapped G cards from positions 1–6 to 1–5 (step 2).  
3. **K1 (R):** Swapped R cards from positions 3–6 to 5–6 (step 3).  
4. **K3 (B):** Swapped B cards from positions 2–3 to 1–2 (step 4).  
5. **K1 (R):** Swapped R cards from positions 5–6 to 1–5 (step 5).  

**Conclusion:**  
The skill is supported by the trajectory's successful steps, where key presses consistently swapped the two cards of the inspected color. Split cases are now fully addressed via the referenced skill, resolving prior untested scenarios.  

### Purpose
Executes key-press swaps for inspected colors, handling both same-half and split configurations through delegated operations.  

### When to Use
- When a key (K1, K2, or K3) is pressed for a color (R, G, or B) in any configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

### Inputs / Expected Context
- A queue of six distinct cards with two cards of the inspected color in positions 1–3 (left half) and/or 4–6 (right half).  

### Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).  
2. Determine the configuration:  
   - If **BOTH_LEFT** or **BOTH_RIGHT:** Swap the two cards within their respective half.  
   - If **SPLIT:** [reuse skill: split-case-right-to-left | when: split configuration | provides: SPLIT case rearrangement].  
3. Adjust the queue to reflect the new arrangement.  

### Verification
- For **BOTH_LEFT/BOTH_RIGHT:** Confirm the two cards of the inspected color have swapped positions within their half.  
- For **SPLIT:** Verify the right card of the inspected color has moved from the right half to the left half, preserving the left card's position.  

### Constraints / Guardrails
- Only applicable to valid color configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Assumes consistent behavior across keys and colors as observed in trajectories.  
- Unchanged queues (e.g., symmetric color positions) are explicitly allowed.  

### Output
- A queue where the two inspected color cards are swapped within their half (BOTH_LEFT/BOTH_RIGHT) or the right card is relocated to the left half (SPLIT).
