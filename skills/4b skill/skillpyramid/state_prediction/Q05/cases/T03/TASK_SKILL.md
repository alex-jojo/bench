# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with the given case and initial queue.

## Possible Strategies
1. Identify the inspected color (G for K3).
2. Locate both G cards in the initial queue.
3. Determine the case (BOTH_RIGHT) and apply the corresponding rearrangement rule.
4. Execute the swap based on the rule.

## Retrieved Lessons
- **state-prediction-q05-h14**: Pressing K3 reverses the order of the two Green cards regardless of their initial positions.
- **state-prediction-q05-h12**: When both Green cards are in the right half (BOTH_RIGHT), they are swapped with the two cards in the right half.

## Execution Checklist
- **Current Queue**: R51, R76, B42, B68, G10, G11
- **Key Pressed**: K3 (G)
- **Case**: BOTH_RIGHT
- **Step 1**: Locate G cards at positions 5 and 6.
- **Step 2**: Apply BOTH_RIGHT rule: Swap the two G cards with the two cards in the right half (positions 4-6).
- **Step 3**: The right half cards are B68 (4), G10 (5), G11 (6). Swap G10 and G11 with B68 and another card. However, since only one non-G card exists in the right half, the rule may instead reverse the order of the two G cards.

## Cautions
- Positional cases determine initial card placement but not swap outcome; always swap inspected color cards.
- Conflicting rules exist between retrieved skills; prioritize the reversal of inspected color cards as per state-prediction-q05-h14.

Current observations and environment feedback always override this skill.