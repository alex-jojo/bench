# Queue Rearrangement for K2 (G) - SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the card queue state after pressing K2 (which inspects color G) when the two G cards are in a SPLIT position configuration (one in positions 1-3, one in 4-6).

## Possible Strategies
1. Identify the positions of both G cards in the current queue
2. Confirm the SPLIT branch condition (one G in front half, one in back half)
3. Apply the K2-SPLIT rearrangement rule from instance-specific patterns
4. Compute the new queue order based on the rule

## Retrieved Lessons
- From "state-prediction-q04-h20": When K2 is pressed and G cards are in SPLIT positions, positions 3 and 6 are swapped. This was observed in multiple trajectories (e.g., step 2 of H20 where B79 and G15 were swapped).
- From "key-color-branch-rearrangement-pattern": The general framework of identifying color positions, determining branch type, and applying key-specific rules.

## Execution Checklist
1. Locate both G cards in the current queue:
   - Current queue: [G45, R64, B95, G34, B37, R89]
   - G cards are at positions 1 and 4 (G45 and G34)

2. Confirm SPLIT branch:
   - Position 1 (front half) and position 4 (back half) → SPLIT case confirmed

3. Apply K2-SPLIT rule:
   - Swap cards in positions 3 and 6 (as per state-prediction-q04-h20)

4. Compute new queue:
   - Original: [G45, R64, B95, G34, B37, R89]
   - After swap: [G45, R64, R89, G34, B37, B95]

## Cautions
- This rule is specific to instance Q04 and may not generalize to other instances
- Only applies when G cards are in SPLIT positions (one in 1-3, one in 4-6)
- Does not account for potential interactions with other colors or additional hidden rules
- If the queue changes unexpectedly, verify if new rules apply for this instance

Current observations and environment feedback always override this skill.