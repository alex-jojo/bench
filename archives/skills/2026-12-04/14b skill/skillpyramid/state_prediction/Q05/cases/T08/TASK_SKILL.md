# Color-Queue Rearrangement Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement-state-prediction: Accurately predict the queue configuration after a key press based on the inspected color's spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspected color (B for K1) and locate its two cards in the queue
2. Validate the position case (BOTH_RIGHT in this scenario)
3. Apply the key-specific rearrangement rule for this case
4. Calculate the new queue configuration based on observed patterns

## Retrieved Lessons
- **color-based-conditional-card-rearrangement**: Establishes that key presses trigger color-specific rules based on spatial distribution
- **state-prediction-q05-h10**: Demonstrates that K1 (B) with BOTH_RIGHT cards moves the first blue card in the right half to the front position
- **state-prediction-q05-h06**: Confirms that position case validation is critical for accurate prediction

## Execution Checklist
1. Confirm inspected color: K1 → B
2. Locate blue cards in current queue: B38 (position 4), B66 (position 5)
3. Validate position case: Both in positions 4-6 → BOTH_RIGHT
4. Apply rule from state-prediction-q05-h10: Move first blue card in right half (B38 at position 4) to front
5. Calculate new queue: [B38, R83, G24, G38, B66, R35]

## Cautions
- Rules may vary between instances; prioritize trajectory-specific evidence
- Position case validation must match exact spatial distribution
- Avoid assuming rules for untested scenarios (e.g., K1 with BOTH_LEFT blue cards)
- When blue cards are in BOTH_RIGHT positions, only the first blue card in the right half is moved to front

Current observations and environment feedback always override this skill.