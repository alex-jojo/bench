# Color-Specific Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key with a specific positional case by applying color-specific rearrangement rules based on card positions and case definitions.

## Possible Strategies
1. Identify the two cards of the target color (R, B, or G) based on the key pressed (K1, K2, or K3).
2. Determine their positional relationship to the case definition (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the case-specific rearrangement rule:
   - **BOTH_LEFT**: Leave the cards unchanged.
   - **BOTH_RIGHT**: Leave the cards unchanged.
   - **SPLIT**: Swap the cards between the halves.
4. Generate the predicted queue state after applying the rule.

## Retrieved Lessons
- **color-specific-position-based-rearrangement-framework**: Guides the application of case-specific rules (BOTH_LEFT/BOTH_RIGHT/SPLIT) to determine rearrangement.
- **state-prediction-q01-h08**: Specifies that BOTH_LEFT cases leave cards unchanged, overriding default swapping behavior.
- **state-prediction-q01-h06**: Confirms that key presses swap color cards regardless of position, but case definitions override this.

## Execution Checklist
- **Identify target color**: K1 → R.
- **Locate both R cards**: Positions 2 (R1) and 3 (R94).
- **Determine positional case**: Both in positions 1–3 → **BOTH_LEFT**.
- **Apply case rule**: Leave the R cards unchanged.
- **Generate predicted queue**: Same as initial queue.

## Cautions
- Case definitions (BOTH_LEFT/BOTH_RIGHT/SPLIT) override default swapping behavior.
- Ensure the same key and case always use the same rearrangement rule.
- Current observations and environment feedback always override this skill.