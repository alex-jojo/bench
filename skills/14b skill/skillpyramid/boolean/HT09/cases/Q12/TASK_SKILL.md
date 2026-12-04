# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions (a-f) for business trip hotel selection and choose the correct hotel from four options.

## Possible Strategies
1. Evaluate conditions in strict order (a → b → c → d → e → f)
2. Check if any of the three predefined conditions are met:
   - Condition 1: Lead guest's first visit (e) with a-d false
   - Condition 2: Train arrival (b) + check-in after 22:00 (d)
   - Condition 3: Three-night booking (c) + two+ travelers (f)
3. If none match, use the default selection

## Retrieved Lessons
- **HT-ht09-h19**: Select Yunbo Hotel if lead guest's first visit (e) is true and conditions a-d are false
- **HT-ht09-h09**: Select Hechuan Hotel for train arrival (b) + late check-in (d)
- **HT-ht09-h08**: Select Hechuan Hotel for three-night booking (c) with two+ travelers (f)

## Execution Checklist
1. Confirm arrival time (20:40) is before 22:00 → condition d is false
2. Verify lead guest has visited before → condition e is false
3. Check arrival mode (flight) → condition b is false
4. Confirm booking covers only one night → condition c is false
5. Verify group size (3 travelers) → condition f is true but insufficient alone
6. Since none of the three conditions are met, apply the default selection

## Cautions
- Conditions must be evaluated in strict order
- Default selection requires explicit mapping (not specified in this context)
- Arrival time comparisons must use local time
- Flight arrival disqualifies condition b (train-only)
- One-night booking disqualifies condition c (requires three nights)

Current observations and environment feedback always override this skill.