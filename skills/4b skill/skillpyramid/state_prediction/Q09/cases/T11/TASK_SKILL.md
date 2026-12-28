# Color-Based Key Rearrangement for Q09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (R) with BOTH_LEFT case on the given initial queue.

## Possible Strategies
1. Map K1 to color R
2. Identify R cards at positions 1 and 3 (BOTH_LEFT)
3. Apply the rearrangement rule for BOTH_LEFT case of K1
4. Predict resulting queue

## Retrieved Lessons
- **K1 (R) in BOTH_LEFT**: Based on the framework and observed rules, when both R cards are in the left half, they are swapped within the left half.
- **K1 (R) in SPLIT**: Move left R to right half (from state-prediction-q09-h11)
- **K1 (R) in BOTH_RIGHT**: Swap with left half cards (from state-prediction-q09-h03)

## Execution Checklist
1. **Map Key to Color**: K1 → R
2. **Locate Cards**: R82 (pos 1), R51 (pos 3)
3. **Position Analysis**: BOTH_LEFT
4. **Apply Rule**: Swap R cards within left half
5. **Predict Queue**: R51 B56 R82 B24 G46 G60

## Cautions
- Rearrangement rules are instance-specific and must be applied consistently for the same key and case.
- Queue state changes are irreversible once pressed.
- The rule for BOTH_LEFT is inferred from the framework and observed patterns, not explicitly stated in retrieved skills.
- Current observations and environment feedback always override this skill.