

# Color-Specific Queue Rearrangement Skill (Instance Q12)

## Application Procedure

When pressing a key (K1, K2, or K3), follow these steps:

1. **Identify the two cards** of the color assigned to the key (K1: Blue, K2: Green, K3: Red).
2. **Determine their positions** in the queue:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in each half.
3. **Apply the rearrangement rule** based on the determined case.

---

## Conditional Rules

### **BOTH_LEFT (Both cards in positions 1–3)**
- **Action**: Swap the two cards to the left half (positions 1–3).
- **Example**: If both cards are in positions 2 and 3, they are swapped to positions 1 and 2.

### **BOTH_RIGHT (Both cards in positions 4–6)**
- **Action**: Swap the two cards to the right half (positions 4–6).
- **Example**: If both cards are in positions 5 and 6, they are swapped to positions 4 and 6.

### **SPLIT (One card in each half)**
- **Action**: Swap the cards to opposite halves:
  - Move the left card to the right half.
  - Move the right card to the left half.
- **Example**: If one card is in position 2 (left) and the other in 5 (right), they are swapped to positions 4 (right) and 3 (left).

---

## Invariant and Constraints

- **Card IDs remain unchanged**: The six card IDs in the queue are fixed; only their positions are modified.
- **Action Cost**: Pressing a key that leaves the queue unchanged (e.g., when cards are already in the correct half) still costs one action.
- **Goal Check**: Reaching a recorded target ends the attempt with reward 1. Exhausting the budget elsewhere earns 0.

---

## Supported Rules

1. **Color-Driven Rearrangement**: Each key press targets the two cards of its assigned color.
2. **Position-Based Rule Application**: The rearrangement rule (BOTH_LEFT, BOTH_RIGHT, SPLIT) is determined by the initial positions of the two cards.
3. **Consistency**: The same key and case (color and split) always use the same rearrangement rule.

---

## Unresolved Cases

1. **Split Rule Mechanics**:
   - The exact mechanism for swapping split cards (e.g., swapping their positions or moving them to halves) is ambiguous. For example, in step 1 (K3 press), red cards at positions 2 and 5 were moved to 2 and 4, but the rule does not specify whether the card at position 5 moved to 4 or another card shifted.
   - Some sources suggest that split cards are swapped to opposite halves, while others imply they might be moved to the front/back of the queue.

2. **Unchanged Queues**:
   - Pressing a key that leaves the queue unchanged (e.g., step 6) still costs an action, but the rule does not explicitly define when this occurs.
   - The unchanged queue in step 6 may result from the key's color cards already being in the correct half (e.g., both right for K1 in step 6).

3. **BOTH_LEFT/BOTH_RIGHT Ambiguity**:
   - Some sources suggest that when both cards are in the same half, they are swapped to the opposite half, while others imply they are swapped within the same half.
   - For example, in step 1 (K3 press), red cards at positions 2 and 5 were moved to 2 and 4, but the rule does not clarify whether the card at position 5 moved to 4 or another card shifted.

---

## Alternative Explanations Preserved

- The **SPLIT** rule could involve swapping cards within the same half, but the data supports a "swap to halves" interpretation.
- The **unchanged queue** in step 6 may result from the key's color cards already being in the correct half (e.g., both right for K1 in step 6).
- The **BOTH_LEFT** rule for K3 in step 2 (R cards at positions 5 and 6) led to a split again, suggesting inconsistent behavior for split cases.

---

## Evidence Cited

- **Trajectory H01**: Steps 1 (K3 split → red cards at 2 and 4), 3 (K2 both right → green cards at 5 and 6), 4 (K1 split → blue cards at 3 and 5), and 6 (K1 both right → no change).
- **Goal Check**: The final queue after all steps does not match the goal, confirming the skill does not guarantee success.
- **Trajectory H15**: K1 swaps Blue cards in the first half, K2 moves split Green cards to the first half, and K3 swaps Red cards in the second half.

---

## Final Notes

This skill synthesizes the most consistent rules from the sources, acknowledges ambiguities in split mechanics and unchanged queues, and preserves alternative explanations for unresolved cases. The rules are based on observed patterns but may require further refinement for edge cases.