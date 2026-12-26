# Key-Press State Prediction for Queue Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, K3) based on the inspected color's card configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify the inspection color** based on the pressed key (K1: G, K2: B, K3: R).
2. **Locate both cards** of the inspection color in the queue.
3. **Determine their position case** (BOTH_LEFT, BOTH_RIGHT, SPLIT).
4. **Apply the key-specific rearrangement rule** for that case, as derived from historical patterns.

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Establishes that the same key and configuration (e.g., K1+BOTH_RIGHT) consistently apply the same rearrangement rule within a trajectory.
- **state-prediction-q10-h05**: Confirms that when G cards are in BOTH_RIGHT (positions 4–6), pressing K1 shifts them left by one position and moves the card at position 4 to the end.
- **state-prediction-q10-h04**: Validates that pressing K1 with G cards in BOTH_RIGHT moves the leftmost G card to the front (position 1), but this may be context-dependent.

## Execution Checklist
1. **Identify the inspection color** (K1: G, K2: B, K3: R).
2. **Locate both cards** of that color in the current queue.
3. **Determine their position case**:
   - **BOTH_LEFT**: Both cards in positions 1–3.
   - **BOTH_RIGHT**: Both cards in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.
4. **Apply the rule** for the identified key and case:
   - **K1 (G) + BOTH_RIGHT**: Shift both G cards left by one position and move the card at position 4 to the end.
   - **K1 (G) + SPLIT**: Move the left G card to the front (position 1).
   - **Other cases**: Rules are unconfirmed; avoid assumptions without explicit evidence.

## Cautions
- **Unconfirmed rules**: Split cases for K1 and K2, and BOTH_LEFT/BOTH_RIGHT for K3, lack sufficient evidence.
- **Context dependency**: Rules may vary across trajectories, so apply only to the current scenario.
- **No action execution**: This skill provides a prediction framework, not executable commands. Use only for reasoning about the queue state.

Current observations and environment feedback always override this skill.