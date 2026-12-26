# Predicting G Split Queue State After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (green) when the color-position case is SPLIT, using established color-position handling rules.

## Possible Strategies
1. Verify G card positions meet SPLIT criteria (one in first three, one in last three)
2. Apply split-specific G card movement rules from state-prediction-q07-h10
3. Calculate new queue state after K3 press operation

## Retrieved Lessons
- **color-position-case-handling**: Use position classification methodology to confirm SPLIT case
- **state-prediction-q07-h10**: For K3 (G) in SPLIT case, apply "no change" transformation
- **state-prediction-q07-h03**: Key press triggered card movement patterns for G in split cases

## Execution Checklist
1. **Verify Position Case**:
   - Confirm G cards are in positions 1 (G23) and 5 (G10) - SPLIT case
2. **Apply Transformation**:
   - For K3 (G) split case: No card movement required (per state-prediction-q07-h10)
3. **Final State**:
   - Queue remains unchanged: [G23, R93, B30, R67, G10, B82]

## Cautions
- Assumes split case handling rules are consistent across identical key-color pairs
- Requires verification of position case before applying transformations
- No movement occurs for G in split cases (confirmed by state-prediction-q07-h10)

Current observations and environment feedback always override this skill.