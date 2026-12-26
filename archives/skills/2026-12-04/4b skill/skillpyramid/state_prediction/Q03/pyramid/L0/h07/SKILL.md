---
name: state-prediction-q03-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
The key press for a color swaps the two cards of that color based on their initial positions:  
- **BOTH_LEFT**: If both cards are in positions 1–3, they are moved to positions 4–6 (opposite half).  
- **BOTH_RIGHT**: If both cards are in positions 4–6, they are moved to positions 1–3 (opposite half).  
- **SPLIT**: If one card is in each half, they are swapped to left and right (e.g., left card moves to left half, right card to right half).  

**Supported Rules:**  
1. **Color-Specific Rearrangement**: Pressing K1 (G), K2 (R), or K3 (B) swaps the two cards of the inspected color based on their initial positions.  
2. **Opposite Half Swap**: When both cards are in the same half, they are moved to the opposite half.  
3. **Split Swap**: When cards are split, they are swapped to left and right halves.  

**Unresolved Cases:**  
- The exact movement when cards are split (e.g., left card moves to left, right card to right) is not fully defined by the trajectory.  
- The rule for "BOTH_LEFT" (moving cards to right) is consistent, but the trajectory does not explicitly confirm this for all cases.  

**Evidence:**  
- Trajectory H07 shows that K1 (G) swaps cards between halves when in the same half (e.g., step 1: right → left; step 4: left → right).  
- K2 (R) and K3 (B) follow similar patterns, confirming the rule for both halves and splits.  
- The final goal is reached via these swaps, validating the rules.  

**Untested Possibility:**  
A key press might rearrange cards differently (e.g., rotating positions) if the cards are split, but the trajectory does not provide evidence for this.
