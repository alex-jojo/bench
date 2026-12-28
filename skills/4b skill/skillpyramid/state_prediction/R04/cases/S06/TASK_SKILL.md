# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by determining the pre-press relationship between stations C and D and applying the corresponding track modification.

## Possible Strategies
1. Analyze the current track configuration to determine if stations C and D are directly connected, indirectly connected, or disconnected.
2. Use retrieved rules to determine the edit (add/remove track) for K2 based on the pre-press relationship.
3. Apply the edit to the track map and verify the result.

## Retrieved Lessons
- For K2 (CD), if the relationship is **disconnected**, the edit is to **add CD** (state-prediction-r04-h10).
- If stations C and D are connected through other stations (e.g., via E), the relationship is **indirect** (state-prediction-r04-h18).
- Current tracks include CE and DE, which create an indirect path between C and D (state-prediction-r04-h06).

## Execution Checklist
- **Step 1**: Check current tracks for direct CD connection. No direct track exists.
- **Step 2**: Verify connectivity through other stations. C → E → D (via CE and DE), so relationship is **indirect**.
- **Step 3**: Apply edit for K2. Since relationship is **indirect**, the edit is to **remove CD** (based on retrieved rules for K2).

## Cautions
- Ensure the relationship classification is accurate before applying edits.
- Cross-check with retrieved skills to maintain consistency in rule application.
- Current observations and environment feedback always override this skill.