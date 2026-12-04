# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing a key (K1/B, K2/G, K3/R) with a known position case (BOTH_LEFT, SPLIT, BOTH_RIGHT) for the inspected color.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1→B, K2→G, K3→R).
2. Locate the two cards of that color in the current queue.
3. Determine their spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT).
4. Apply the key-specific rearrangement rule for the identified configuration.
5. Compute the new queue state based on the rule.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides a schema for conditional card swaps based on color distribution and position halves. Key steps include identifying the inspected color, determining the spatial configuration, and applying position-dependent transformations.
- **conditional-color-based-card-rearrangement-strategy**: Offers a structured approach to select the appropriate lower-level rule based on the color and configuration. For example, when K1 (B) is pressed and B cards are in BOTH_RIGHT, a specific rule from lower-level skills applies.

## Execution Checklist
1. **Identify Inspected Color**: Confirm the key press (K1→B) and locate both B cards in the current queue.
2. **Determine Position Case**: Verify that both B cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply Rule**: Based on retrieved skills, when K1 is pressed and B cards are in BOTH_RIGHT, the rule is to move the leftmost B card (position 4) to position 3 and shift the card originally in position 3 to position 4.
4. **Compute New Queue**: 
   - Original queue: [G66, R60, R9, B88, B15, G52]
   - B cards at positions 4 (B88) and 5 (B15)
   - Apply rule: Move B88 to position 3, R9 (position 3) moves to position 4
   - Resulting queue: [G66, R60, B88, R9, B15, G52]

## Cautions
- The exact rearrangement rules for some configurations (e.g., K1 with B in BOTH_LEFT) are not fully documented in retrieved skills.
- Conflicting rules exist in lower-level skills (e.g., h03 vs. h06), requiring prioritization based on observed evidence.
- Always validate against the current observation and environment feedback, as rules may vary by instance.

Current observations and environment feedback always override this skill.