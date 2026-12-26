

```markdown
# Key-Color Rearrangement Skill for Queue Instance Q06

## Application Procedure

1. **Identify the Key and Color**: Determine the key (K1: Green, K2: Blue, K3: Red) and its assigned color.
2. **Determine the Case**: Check the positions of the two cards of the assigned color:
   - **SPLIT**: One card in positions 1–3 (left half), one in 4–6 (right half).
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
3. **Apply the Rule**:
   - **SPLIT**: Swap the two cards to each other's halves.
   - **BOTH_LEFT**: Move both cards to the right half (positions 4–6).
   - **BOTH_RIGHT**: Move both cards to the left half (positions 1–3).
4. **Check for Goal Completion**: If the queue matches the target state, the attempt ends with reward 1. Otherwise, the action costs 1 and continues.

## Conditional Rules

- **SPLIT Case**:
  - Swap the two cards to each other's halves (e.g., left card moves to right half, right card moves to left half).
  - Example: Cards in positions 3 (left) and 4 (right) → swapped to positions 2 and 3.

- **BOTH_LEFT Case**:
  - Move both cards to the right half (positions 4–6).
  - Example: Cards in positions 1 and 2 → moved to positions 4 and 5.

- **BOTH_RIGHT Case**:
  - Move both cards to the left half (positions 1–3).
  - Example: Cards in positions 4 and 5 → moved to positions 2 and 3.

- **Unchanged Queue**:
  - If the two cards are already in the correct positions for the goal, the queue remains unchanged. This may occur if the cards are in the goal state or if the action has no effect (e.g., already in the correct half).

## Resolved Rules

- **Color-Specific Action**: Only the two cards of the assigned color are affected by the key press.
- **Position-Based Rearrangement**: The case (SPLIT, BOTH_LEFT, BOTH_RIGHT) determines the action.
- **Cost of Action**: Pressing any key (even if the queue remains unchanged) costs 1 action.

## Unresolved Cases

1. **Same-Half Movement**:
   - Some sources suggest that cards in the same half may be rotated within the half instead of moved to the other half. This is not confirmed by the trajectory and remains ambiguous.
   - Example: Cards in positions 1 and 2 (BOTH_LEFT) may be swapped within the left half instead of moving to the right.

2. **Goal Completion**:
   - The exact conditions for reaching the goal state are not fully resolved. Some steps may leave the queue unchanged (e.g., cards already in the correct positions), but this is not consistently confirmed across all sources.

3. **Split Case Exceptions**:
   - In some steps, split cards may not be swapped (e.g., K1 in step 3 of H04). This could indicate an exception or alternative rule not fully captured by the general SPLIT rule.

## Evidence from Trajectories

- **H01, H03, H05, H10, H13, H17, H20**: Support the movement of same-half cards to the other half and swapping of split cards.
- **H02, H03, H04, H15**: Suggest that some cases may involve rotation within the half or exceptions for split cards.
- **H06**: Proposes a color swap with the opposite color, but this is not consistently supported by other sources.

## Example Scenarios

- **SPLIT Case**:
  - Before: G cards in positions 3 (left) and 4 (right).
  - After: G cards in positions 2 (left) and 3 (right).

- **BOTH_LEFT Case**:
  - Before: B cards in positions 1 and 2.
  - After: B cards in positions 4 and 5.

- **BOTH_RIGHT Case**:
  - Before: R cards in positions 4 and 5.
  - After: R cards in positions 2 and 3.

## Conclusion

The skill is based on the consistent movement of same-half cards to the opposite half and swapping of split cards. However, some ambiguities remain, particularly regarding the exact mechanics of same-half movement and exceptions in split cases. The agent should follow the majority-supported rules while being aware of potential exceptions.