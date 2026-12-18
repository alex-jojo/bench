

```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q11

## Application Procedure
1. **Before each press**, determine the color of the key (K1=R, K2=G, K3=B) and the positions of its two cards in the queue.
2. **Classify the case** as BOTH_LEFT (both cards in positions 1–3), BOTH_RIGHT (both in 4–6), or SPLIT (one in each half).
3. **Apply the corresponding rule** for the key and case, ensuring consistency with previously observed behavior for the same key and case.
4. **Record the new queue state** after applying the rule. If the queue remains unchanged, the action still costs one budget.

## Conditional Rules

### K1 (Red, R)
- **BOTH_LEFT**: No observed effect in trajectory. Rule remains unresolved.
- **BOTH_RIGHT**:  
  - **Rule**: Move the left R card to position 1, and the right R card to position 3 (preserving order).  
  - *Example*: Initial positions [5, 6] → [1, 3].  
  - *Evidence*: H01 (step 4), H04 (step 7), H14 (step 4).  
- **SPLIT**:  
  - **Rule**: Move the left R card to position 1, leaving the right R card unchanged.  
  - *Example*: Initial positions [2, 6] → [1, 6].  
  - *Evidence*: H03 (step 1), H06 (step 1), H17 (step 3).  
  - *Unresolved*: In H06 (step 4), the left R card moved from position 3 to 1, suggesting a possible variation (e.g., swapping with position 1). Further testing required.

### K2 (Green, G)
- **BOTH_LEFT**:  
  - **Rule**: Move both G cards to the right half (positions 4–6), preserving their order.  
  - *Example*: Initial positions [1, 2] → [4, 5].  
  - *Evidence*: H01 (step 1), H04 (step 2), H14 (step 1).  
- **BOTH_RIGHT**:  
  - **Rule**: Move both G cards to the left half (positions 1–3), preserving their order.  
  - *Example*: Initial positions [4, 6] → [3, 4].  
  - *Evidence*: H01 (step 1), H04 (step 2), H19 (step 1).  
- **SPLIT**:  
  - **Rule**: Move the right G card to position 4, leaving the left G card unchanged.  
  - *Example*: Initial positions [3, 5] → [3, 4].  
  - *Evidence*: H03 (step 2), H06 (step 3), H10 (step 1).  
  - *Unresolved*: In H04 (step 1), pressing K2 during SPLIT swapped R cards, suggesting a potential interaction with other colors. Further testing required.

### K3 (Blue, B)
- **BOTH_LEFT**:  
  - **Rule**: Move the left B card to position 4, leaving the right B card unchanged.  
  - *Example*: Initial positions [1, 2] → [4, 2].  
  - *Evidence*: H01 (step 1), H04 (step 2), H07 (step 1).  
- **BOTH_RIGHT**:  
  - **Rule**: Move the right B card to position 5, leaving the left B card unchanged.  
  - *Example*: Initial positions [5, 6] → [5, 5].  
  - *Evidence*: H01 (step 1), H04 (step 2), H10 (step 1).  
  - *Unresolved*: In H06 (step 4), pressing K3 during BOTH_RIGHT left the queue unchanged, suggesting no effect or an anomaly. Further testing required.  
- **SPLIT**:  
  - **Rule**: Move the left B card to position 2 and the right B card to position 5.  
  - *Example*: Initial positions [3, 6] → [2, 5].  
  - *Evidence*: H03 (step 3), H07 (step 2), H17 (step 2).  
  - *Unresolved*: In H06 (step 4), pressing K3 during SPLIT moved the left B card to position 6 and the right B card to position 4, suggesting a variation (e.g., swapping with other cards). Further testing required.

## Unresolved Cases
- **K1 BOTH_LEFT**: No observed effect in any trajectory. Rule remains unresolved.  
- **K2 SPLIT (variant)**: In H04 (step 1), pressing K2 during SPLIT swapped R cards, which may indicate an interaction with other colors.  
- **K3 BOTH_RIGHT (variant)**: In H06 (step 4), pressing K3 during BOTH_RIGHT left the queue unchanged, which may indicate no effect or an anomaly.  
- **K3 SPLIT (variant)**: In H06 (step 4), pressing K3 during SPLIT moved the left B card to position 6 and the right B card to position 4, suggesting a potential rule variation.  

## Notes
- **Consistency**: The same key and case always use the same rule across all steps in the trajectory.  
- **Terminal Reward**: The rules are validated by achieving the goal (reward 1) in some trajectories (e.g., H06), but not in others (e.g., H02).  
- **Generalization**: Rules are based on observed transitions in the provided trajectories and may not generalize to untested cases.  
- **Action Cost**: Even if the queue remains unchanged, the action still costs one budget.  
```