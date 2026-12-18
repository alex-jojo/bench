# Predict K3 Rearrangement for R-BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) when both R cards are in the right half (positions 4–6).

## Possible Strategies
1. Confirm K3's target color is R (from inspection_colors)
2. Verify the current queue has both R cards in positions 4–6
3. Apply the R-BOTH_RIGHT rearrangement rule: swap the two R cards
4. Output the new queue state after the swap

## Retrieved Lessons
- **state-prediction-q06-h15**: For K3 (R) BOTH_RIGHT, swap the two R cards (e.g., positions 4↔6)
- **state-prediction-q06-h06**: For K3 (R) BOTH_RIGHT, no change (conflicting rule, but h15 provides explicit swap example)

## Execution Checklist
- **Current queue**: B36 B89 G60 R2 R82 G73
- **Step 1**: Confirm R cards are in positions 4 (R2) and 5 (R82) → BOTH_RIGHT case
- **Step 2**: Apply R-BOTH_RIGHT rule: swap positions 4 and 5
- **Resulting queue**: B36 B89 G60 R82 R2 G73

## Cautions
- Conflicting rules between h06 (no change) and h15 (swap) exist; prioritize h15's explicit swap example
- Verify position numbering (1–6 from front to back)
- No action required beyond state prediction

Current observations and environment feedback always override this skill.