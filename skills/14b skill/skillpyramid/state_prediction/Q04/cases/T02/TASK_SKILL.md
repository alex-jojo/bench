# Key-Press Queue Prediction for Q04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue transformations after key presses in Q04 instance, focusing on color-specific positional rules.

## Possible Strategies
1. Identify target color cards based on pressed key (K1→R, K2→G, K3→B)
2. Determine positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. Apply instance-specific rearrangement rules from observed trajectories

## Retrieved Lessons
- From state-prediction-q04-h11: When both R cards are in the right half (positions 4-6), pressing K1 swaps the rightmost R to the front (position 1) and moves the original first card to the end (position 6)
- From state-prediction-q04-h05: Confirmed K1/R BOTH_RIGHT case involves position 1-6 swap
- From key-color-positional-rearrangement-schema: Emphasizes key-specific conditional logic based on color distribution

## Execution Checklist
1. Confirm target color: K1→R
2. Locate R cards in current queue: R13 (position 5), R43 (position 6)
3. Validate positional case: Both R cards in positions 4-6 → BOTH_RIGHT
4. Apply K1/BOTH_RIGHT rule: Swap position 1 (G83) with position 6 (R43)
5. Construct new queue: [R43, B68, G92, B53, R13, G83]

## Cautions
- Rules are instance-specific and may not generalize across different Q04 configurations
- No evidence for K1 behavior when R cards are in BOTH_LEFT or SPLIT configurations
- Always verify against observed trajectory patterns when multiple rules could apply

Current observations and environment feedback always override this skill.