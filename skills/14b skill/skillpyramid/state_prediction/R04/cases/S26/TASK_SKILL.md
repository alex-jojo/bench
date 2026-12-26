# Track Modification Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press by evaluating the pre-press relationship of the inspection pair and applying the corresponding edit rule.

## Possible Strategies
1. **Classify the pre-press relationship** between the inspection pair's stations (direct, indirect, disconnected).
2. **Apply button-specific edit rules** based on the relationship:
   - For K1 (AB): 
     - *Direct* → Add CE (as observed in state-prediction-r04-h19 and state-prediction-r04-h16).
     - *Disconnected* → Add AB (as observed in state-prediction-r04-h10 and state-prediction-r04-h13).
   - For K2 (CD): 
     - *Disconnected* → Add CD (as observed in state-prediction-r04-h12 and state-prediction-r04-h19).
     - *Indirect* → Remove BD (as observed in state-prediction-r04-h12 and state-prediction-r04-h19).
   - For K3 (BE): 
     - *Direct* → Remove BE (as observed in state-prediction-r04-h12 and state-prediction-r04-h19).
     - *Disconnected* → Add DE (as observed in state-prediction-r04-h12 and state-prediction-r04-h19).

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern** provides a schema for relationship-based edits, emphasizing that the inspection pair's relationship determines the edit type.
- **state-prediction-r04-h19** confirms that pressing K1 when AB is direct adds CE, and pressing K2 when CD is disconnected adds CD.
- **state-prediction-r04-h13** highlights that K2 removes BD when CD is indirectly connected, and K3 adds DE when BE is disconnected.

## Execution Checklist
1. **Classify the relationship** between the inspection pair's stations:
   - For K1 (AB): Check if AB exists (direct), or if A and B are connected via other stations (indirect), or if no path exists (disconnected).
   - Current tracks include AB, so the relationship is **direct**.
2. **Apply the rule for K1 (AB) with direct relationship**:
   - Add the track **CE** (as per state-prediction-r04-h19 and state-prediction-r04-h16).
3. **Update the track map**:
   - Keep all existing tracks (AB, AC, AD, AE, BC, BD, CD) and add **CE**.

## Cautions
- The rule for K1 when the relationship is direct (add CE) is derived from specific trajectories and may not generalize without further evidence.
- If the inspection pair's relationship is not explicitly covered by the rules, the skill may fail to predict the correct edit.
- Always verify the pre-press relationship before applying the edit, as the same button can have different effects based on the relationship.

Current observations and environment feedback always override this skill.