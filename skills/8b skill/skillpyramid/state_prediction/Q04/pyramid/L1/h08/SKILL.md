---
name: state-prediction-q04-h08
description: |
  Skill delegating SPLIT case to split-case-right-to-left and handling BOTH_LEFT with specific swaps
---

### Skill:  
**Rule:** For SPLIT configurations, delegate to split-case-right-to-left. For BOTH_LEFT, swap inspected color cards with right-half cards.

**Applicability:**  
- **Split Case:** Handled via [reuse skill: split-case-right-to-left | when: SPLIT | provides: right-to-left move]  
- **Both Left Case:** Observed in step 4 (K1: red cards at 1 and 3 → after press, red cards remain in 1 and 3, but other cards are rearranged).  

### When to Use
- When a key (K1, K2, or K3) is pressed for a color (R, G, or B) in a SPLIT or BOTH_LEFT configuration.

### Inputs / Expected Context
- A queue of six distinct cards with two cards of the inspected color in positions 1–3 (left half) or 4–6 (right half).

### Workflow
1. Identify the inspected color based on the pressed key (K1=R, K2=G, K3=B).  
2. Check if the color is in a SPLIT configuration (one card in left half, one in right half).  
   - If SPLIT: [reuse skill: split-case-right-to-left | when: SPLIT | provides: right-to-left move]  
   - If BOTH_LEFT: Swap the two left-half cards with the first two right-half cards.  
3. Adjust the queue to reflect the new arrangement.  

### Verification
- For SPLIT: Confirm the right card moved from right half to left half (per split-case-right-to-left).  
- For BOTH_LEFT: Verify left cards remain in 1–3, right cards occupy 4–6.  

### Constraints / Guardrails
- Only applicable to SPLIT or BOTH_LEFT configurations.  
- Assumes consistent behavior for BOTH_LEFT, though exact mechanics are unresolved.  

### Output
- A queue with SPLIT case resolved via split-case-right-to-left or BOTH_LEFT cards swapped with right-half cards.
