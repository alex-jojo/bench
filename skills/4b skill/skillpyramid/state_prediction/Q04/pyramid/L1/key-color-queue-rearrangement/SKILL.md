---
name: key-color-queue-rearrangement
description: |
  High-level pattern for rearranging the queue based on key colors (R/G/B) and card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT), enabling the resolution of target states through systematic key presses.
---

# Key-Color Queue Rearrangement Framework

## Purpose
Provide a general framework for rearranging the queue based on key colors (R/G/B) and card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT), enabling the resolution of target states through systematic key presses.

## When to Use
- When the goal requires rearranging cards of specific colors based on their initial positions.
- When the queue contains two cards of the inspected color in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).

## Inputs / Expected Context
- Current queue state (6 distinct cards).
- Key color (R/G/B) and case (BOTH_LEFT/BOTH_RIGHT/SPLIT) for the current press.
- Target queue configuration.

## Workflow
1. **Identify Key Color**: Determine the color associated with the key (K1=R, K2=G, K3=B).
2. **Locate Cards**: Find the two cards of the key's color in the queue.
3. **Check Positions**: 
   - If both cards are in the **first half** (positions 1–3), apply the **BOTH_LEFT** rule.
   - If both cards are in the **second half** (positions 4–6), apply the **BOTH_RIGHT** rule.
   - If one card is in each half, apply the **SPLIT** rule.
4. **Rearrange**: 
   - **BOTH_LEFT**: Swap or move the cards to the right half.
   - **BOTH_RIGHT**: Swap or move the cards to the left half.
   - **SPLIT**: Swap the cards between halves.
5. **Iterate**: Repeat until the target queue is achieved.

## Verification
- Confirm the queue matches the target state after a sequence of key presses.
- Ensure the same key and case consistently apply the same rearrangement rule.

## Constraints / Guardrails
- The same key and case must use consistent rules (e.g., SPLIT → swap between halves).
- A press that leaves the queue unchanged still costs one action.
- The target state must be reachable within the budget.

## Output
A rearranged queue that aligns with the target state, achieved through systematic key presses based on color and position rules.
