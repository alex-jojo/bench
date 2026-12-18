---
name: state-prediction-q08-h06
description: |
  Skill: Rearrangement Rules for K2 and K3 with Position-Based Logic
---

### Skill: Rearrangement Rules for K2 and K3 with Position-Based Logic

**Supported Rules:**

1. **K3 (Color B) - Split Case:**  
   When both B cards are in split positions, use the shared position-based logic to identify their positions. Pressing K3 shifts the left card one position to the right and the right card one position to the right. If the right card reaches the end of the second half, it wraps to the start of the first half.  
   - *Example:* Initial split positions (1, 4) → after K3, positions (2, 5); next press (2, 5) → (3, 6); next press (3, 6) → (1, 4).  

2. **K2 (Color R) - Both_Left Case:**  
   When both R cards are in the first half, use the shared position-based logic to identify their positions. Pressing K2 moves the left R card to position 3 and the right R card to position 4.  
   - *Example:* Initial positions (2, 3) → after K2, positions (3, 4).  

**Unresolved Cases:**  
- **K1 (Color G):** No evidence is provided to determine its rearrangement rules.  
- **K3 - Other Cases:** The rules for K3 when both cards are in the first half (BOTH_LEFT) or second half (BOTH_RIGHT) are untested.  
- **K2 - Other Cases:** The rule for K2 when cards are split (e.g., one in first half, one in second) is not established.  

**Observations:**  
- The trajectory shows that K3's split rule is consistent across steps, while K2's both_left rule is confirmed.  
- The terminal reward (0) indicates the goal state was not achieved within the budget, but individual steps (e.g., K3's split effect) were correct.  

**Caveats:**  
- This skill is limited to the observed cases in the trajectory. Other scenarios (e.g., K3's BOTH_LEFT/BOTH_RIGHT, K2's split) require further testing.  
- The rules for K1 remain unknown and must be determined separately.  

**Cited Trajectory:** H06 (steps 1–4).

## Workflow
1. **Identify Positions**: [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]  
2. **Determine Case**: Based on the shared skill's output, classify the positions as BOTH_LEFT, BOTH_RIGHT, or SPLIT.
3. **Apply Key-Specific Transformations**:
   - **K3 (B) - Split**: Shift both cards right, wrapping as needed.
   - **K2 (R) - Both_Left**: Move left card to position 3, right card to position 4.
4. **Validate**: Confirm the queue state after transformation aligns with the defined rules.

## Constraints / Guardrails
- Requires exactly two cards of the target color.
- Cannot be used when the color's cards are in ambiguous positions (e.g., overlapping halves).
- Dependent on the shared skill's accuracy for position detection and case classification.
