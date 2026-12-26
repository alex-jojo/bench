# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1/B, K2/G, K3/R) based on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. **Identify the target color** based on the key pressed (K1→B, K2→G, K3→R).
2. **Validate the position case** (BOTH_LEFT, SPLIT, BOTH_RIGHT) by checking the positions of the two cards of the target color.
3. **Apply the key-specific rearrangement rule** for the identified color and position case, using evidence from observed trajectories.
4. **Predict the final queue state** by applying the rule to the current configuration.

## Retrieved Lessons
- **color-based-card-rearrangement-logic**: Provides the structural framework for conditional card swaps/moves based on color distribution and position halves.
- **conditional-color-based-card-rearrangement-strategy**: Guides the dynamic selection of lower-level rules based on the inspected color's spatial configuration.
- **state-prediction-q02-h03**: Observed that pressing K1 with both blue cards in the right half moves them to positions 3 and 5.
- **state-prediction-q02-h06**: Indicates that pressing K1 with split blue cards swaps positions 1 and 4, and pressing K1 with both blue cards in the right half moves them to the left.

## Execution Checklist
1. **Identify the target color** (K1→B).
2. **Locate the two blue cards** in the current queue:
   - B48 (position 1), B31 (position 2).
3. **Validate position case**:
   - Both blue cards are in positions 1–3 → **BOTH_LEFT**.
4. **Apply the rule for K1 (B) with BOTH_LEFT**:
   - No explicit rule is documented for this case in the provided evidence.
   - Based on similar cases (e.g., K1 with both blue in the right half moves them to the left), infer that pressing K1 with both blue in the left half might **rotate the left half** (positions 1–3) or **swap the blue cards**.
   - Since no definitive rule exists, the queue may remain unchanged (but this contradicts the task's requirement to predict a change).

## Cautions
- **Rearrangement rules are instance-specific** and may not generalize across different key/position cases.
- **Lack of explicit rules for K1 with BOTH_LEFT** may lead to incorrect predictions.
- **Environment feedback must override** this skill if new rules are observed during execution.

Current observations and environment feedback always override this skill.