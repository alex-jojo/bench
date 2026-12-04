# Key-Color Queue Prediction for Q04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the inspected color's positional configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) for instance Q04.

## Possible Strategies
1. Identify the inspected color based on the pressed key (K1→R, K2→G, K3→B)
2. Locate the two cards of the inspected color in the queue
3. Determine their positional configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
4. Apply the key-specific rearrangement rule for that configuration

## Retrieved Lessons
- Key-Color Positional Rearrangement Schema: Provides general framework for key-activated rearrangements based on color distribution and configuration
- State-Prediction-Q04-H20: Observed that when both B cards are in the left half (BOTH_LEFT), pressing K3 swaps position 1 with position 3

## Execution Checklist
1. Confirm the pressed key (K3) corresponds to inspected color B
2. Identify B cards in the queue: B20 (position 2) and B89 (position 3)
3. Verify positional case: Both B cards are in positions 2-3 (BOTH_LEFT)
4. Apply the K3-BOTH_LEFT rule from H20: Swap position 1 (R29) with position 3 (B89)
5. Resulting queue: [B89, B20, R29, R31, G37, G35]

## Cautions
- Rearrangement rules may vary by instance and require verification
- Positional cases must be precisely determined before applying rules
- Some rules (e.g., K3 on SPLIT B) remain untested and require further observation

Current observations and environment feedback always override this skill.