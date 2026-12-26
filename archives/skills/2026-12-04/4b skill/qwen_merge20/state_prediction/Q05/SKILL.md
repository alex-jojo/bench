

# Markdown Skill for Queue Rearrangement

## Application Procedure

1. **Identify the color assigned to the key** (K1: Blue, K2: Red, K3: Green).
2. **Determine the case** (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the positions of the two cards of the color before the press.
3. **Apply the corresponding rule**:
   - **SPLIT**: Swap the two cards.
   - **BOTH_LEFT**: Move one card to the opposite half (right), leaving the other in the left.
   - **BOTH_RIGHT**: Move one card to the opposite half (left), leaving the other in the right.
4. **Check if the queue matches the target state**. If it does, the reward is **1**; otherwise, the reward is **0**.
5. **Each key press costs one action**, even if the queue remains unchanged.

---

## Conditional Rules

### **SPLIT Case (one card in each half)**
- **Action**: Swap the two cards of the assigned color.
- **Example**: Pressing K3 (G) on split G cards (positions 4 and 5) swaps them to positions 1 and 5.

### **BOTH_LEFT Case (both cards in positions 1–3)**
- **Action**: Move one card to the opposite half (right), leaving the other in the left.
- **Example**: Pressing K2 (R) on both cards in the left half (positions 4 and 6) moves one to the left half (position 2), leaving the other in the right.

### **BOTH_RIGHT Case (both cards in positions 4–6)**
- **Action**: Move one card to the opposite half (left), leaving the other in the right.
- **Example**: Pressing K1 (B) on both cards in the right half (positions 4 and 6) moves one to the left half (position 1), leaving the other in the right.

---

## Unresolved Cases

1. **H01 Step 4**: Pressing K1 (B) on both cards in the right half (positions 4 and 6) resulted in both cards moving to the right half, contradicting the rule of moving one to the opposite half. This suggests a possible exception or alternative behavior for K1 in this case.
2. **H19 Step 1**: Pressing K2 (R) on both cards in the left half (positions 1 and 2) resulted in G cards being swapped instead of R cards, indicating a possible error in the trajectory or an untested rule where the key swaps the color of the first card in the queue.

---

## Terminal Reward

- **Reward 1**: Achieved if the queue matches the target state (["G86", "R16", "G77", "R79", "B22", "B26"]).
- **Reward 0**: Achieved if the queue does not match the target state or if the budget is exhausted.

---

## Notes

- The queue always contains six distinct cards, with each color (Blue, Red, Green) appearing exactly twice.
- The same key and case (e.g., K3 with SPLIT) always use the same rearrangement rule.
- The exact mechanism for moving one card to the opposite half in same-half cases remains partially untested, as observed in some trajectories.