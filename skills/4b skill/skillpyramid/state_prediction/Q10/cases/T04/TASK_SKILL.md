# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized pattern for handling key presses (K1-G, K2-B, K3-R) by determining card rearrangements based on color-specific positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify the key and color**: Determine the active key (K1, K2, or K3) and its associated color (G, B, or R).
2. **Assess positional branch**: Check the positions of the two cards of the inspected color:
   - BOTH_LEFT: Both cards in positions 1–3.
   - BOTH_RIGHT: Both cards in positions 4–6.
   - SPLIT: One card in each half (positions 1–3 and 4–6).
3. **Apply color-specific rule**: Execute the rearrangement rule defined by the key and branch (e.g., swap, move, or reposition cards).
4. **Execute action**: Perform the rearrangement based on the rule, ensuring the queue reflects the new card positions.

## Retrieved Lessons
- **K1 (G) in BOTH_LEFT**: Move the two G cards to the front (positions 1 and 2) if they are in the left half. If already in the front, no change occurs.
- **K2 (B) in BOTH_RIGHT**: No change (cards remain in their positions).
- **K3 (R) in SPLIT**: Move both R cards to the right half (positions 4–6).

## Execution Checklist
- **Check current queue**: Confirm the positions of the two cards of the inspected color (G for K1).
- **Determine positional case**: Verify if both cards are in the left half (BOTH_LEFT), right half (BOTH_RIGHT), or split (SPLIT).
- **Apply rule for K1 (G) in BOTH_LEFT**: If both G cards are in positions 1–3, move them to the front (positions 1 and 2). If already in the front, the queue remains unchanged.
- **Simulate queue transformation**: Generate the next_state by rearranging cards according to the rule.

## Cautions
- **No change scenarios**: If the queue is already in the desired configuration, the action still costs one action but leaves the queue unchanged.
- **Rule consistency**: Ensure the rule applies uniformly across all instances for the same key and case.
- **Unverified cases**: Rules for K1 (G) in BOTH_LEFT may require adjustment if the initial queue already satisfies the condition.

Current observations and environment feedback always override this skill.