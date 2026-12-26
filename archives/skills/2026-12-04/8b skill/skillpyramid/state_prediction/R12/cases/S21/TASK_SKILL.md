# Predict Track Classification Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the connectivity classification (direct/indirect/disconnected) of the inspection pair **AB** before pressing **K1**, based on the current track configuration.

## Possible Strategies
1. Confirm the presence of the direct track **AB** in the current map state.
2. Evaluate if any indirect routes exist between **A** and **B** through other stations (e.g., via C, D, or E).
3. Classify the pair based on track presence and connectivity rules.

## Retrieved Lessons
- **state-prediction-r12-h12**: Pressing **K1 (AB)** toggles the direct track between **A** and **B**. The classification before the press depends on the current track state.
- **state-prediction-r12-h16**: The inspection pair **AB** is directly connected if the track **AB** exists in the current map state.
- **state-prediction-r12-h01**: Use track presence and connectivity analysis to determine the classification. If **AB** exists, the classification is **direct**.

## Execution Checklist
- **Current Tracks**: AB, AC, AD, AE, BD, BE, CE, DE
- **Inspection Pair**: AB
- **Classification Before Press**:
  - Direct: Track **AB** exists (confirmed in current tracks).
  - Indirect: No indirect route exists between **A** and **B** (all other paths require **AB** to be removed).
  - Disconnected: Not applicable (direct track exists).

## Cautions
- Assumes the button press will toggle the track **AB** (remove it if present).
- The classification is based solely on the current map state before the press.
- No indirect routes exist between **A** and **B** in the current configuration.

Current observations and environment feedback always override this skill.