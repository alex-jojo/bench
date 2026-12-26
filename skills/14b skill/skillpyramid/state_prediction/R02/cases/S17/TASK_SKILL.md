# Track Edit Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB) by applying relationship-based track modification rules.

## Possible Strategies
1. Classify AB relationship state (direct/indirect/disconnected) using connectivity analysis
2. Apply button-specific rules from retrieved skills:
   - If AB is direct: Add CD (per state-prediction-r02-h04)
   - If AB is indirect: Add AB (per state-prediction-r02-h12)
   - If AB is disconnected: Remove CE (per state-prediction-r02-h13)

## Retrieved Lessons
- **state-prediction-r02-h04** defines explicit rules for K1: 
  - Direct AB → Add CD
  - Indirect AB → Add AB
  - Disconnected AB → Remove CE
- **state-prediction-r02-h12** confirms that when AB is indirectly connected (e.g., via E and C), pressing K1 adds AB
- **state-prediction-r02-h13** shows K1 removes CE when AB is disconnected

## Execution Checklist
1. Analyze initial tracks: AB, AC, AD, AE, BC, BD, BE, CE
2. Determine AB relationship:
   - AB is directly connected (track AB exists)
3. Apply rule for K1 when AB is direct:
   - Add CD track
4. Maintain all other tracks unchanged

## Cautions
- Rules are specific to K1 and AB relationship state
- Always verify AB relationship classification first
- Do not modify tracks other than the rule-specified target
- Rule for direct AB (add CD) comes from state-prediction-r02-h04 and is not explicitly mentioned in other skills

Current observations and environment feedback always override this skill.