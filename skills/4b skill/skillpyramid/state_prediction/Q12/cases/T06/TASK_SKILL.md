# Color-Based Key-Driven Card Rearrangement Merged

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K2 with the specified case (SPLIT) and color (Green), following the rearrangement rules for the target color and position branch.

## Possible Strategies
1. Identify the two Green cards in the queue.
2. Determine if their positions fall under SPLIT (one in each half).
3. Apply the specific rule for K2 (Green) with SPLIT: swap the back Green card with position 3.
4. Generate the new queue state after the rearrangement.

## Retrieved Lessons
- **K2 (G) with SPLIT**: Swap the back G card with position 3 (as observed in trajectory H17 and H20).
- **Position checks**: Confirm the Green cards are split (one in front, one in back).
- **Consistency**: The rule for K2 in SPLIT consistently moves the back G card to position 3.

## Execution Checklist
- **Locate Green cards**: Identify positions of both Green cards (G49 at 2, G97 at 5).
- **Determine case**: Confirm SPLIT (one in front half, one in back half).
- **Apply rule**: Swap G97 (position 5) with position 3 (current card: B58).
- **Generate new queue**: B48, G49, G97, R10, B58, R30.

## Cautions
- Assumes the same key and case use consistent rearrangement rules.
- Does not account for external environmental changes.
- Verify the rule applies to the specific key and case (K2, SPLIT) as per the provided examples.

Current observations and environment feedback always override this skill.