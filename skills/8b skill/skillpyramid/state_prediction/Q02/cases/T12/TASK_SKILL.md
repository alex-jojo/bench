# Color-Based Card Rearrangement for K2 (Green) in BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) when both green cards are in the right half (positions 4–6).

## Possible Strategies
1. **Identify Target Color**: Confirm K2 corresponds to Green (G).
2. **Assess Position Distribution**: Verify both G cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply Rearrangement Logic**: Move the leftmost G card to position 1, keeping the rightmost G in its original position.

## Retrieved Lessons
- **K2 (G) - BOTH_RIGHT**: Move the leftmost G card to position 1 (as per state-prediction-q02-h04).
- **Consistent Behavior**: The same key-case rule applies (e.g., K2 in BOTH_RIGHT always moves the leftmost card to position 1).

## Execution Checklist
- **Current Queue**: [B94, B85, R41, R78, G14, G62] (positions 1–6).
- **Step 1**: Press K2. 
- **Result**: Move leftmost G (G14 at position 5) to position 1. The rightmost G (G62 at position 6) remains unchanged.
- **Final Queue**: [G14, B94, B85, R41, R78, G62].

## Cautions
- Ensure both G cards are in the right half before applying the rule.
- Verify the action budget is sufficient (1 action remaining).
- If the queue remains unchanged, recheck the position distribution or consider alternative rules (e.g., split case).

Current observations and environment feedback always override this skill.