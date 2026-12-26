# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip metadata against company policy conditions to select the appropriate contract hotel from four available options.

## Possible Strategies
1. Parse trip details to extract boolean conditions (a-f)
2. Evaluate conditions in strict priority order (a → b → c → d → e → f)
3. Apply the first true condition's corresponding hotel rule
4. Default to specified hotel if no conditions match

## Retrieved Lessons
- From HT-ht06-h03: When condition a (early meeting) AND e (first visit) are both true, Songting Hotel is selected.
- From HT-ht06-h08: When a is true but e is false, Songting Hotel was incorrectly selected, suggesting a mapping ambiguity.
- From HT-ht06-h02: When a (early meeting), b (train arrival), and c (3+ nights) are true, Qinglan Hotel is selected.

## Execution Checklist
1. **Parse Trip Facts**:
   - a = Meeting starts before 09:00 on morning after check-in (True: 08:45)
   - b = Final intercity leg is a train (False: Flight + metro)
   - c = 3+ consecutive nights (True: 4 nights)
   - d = Arrival ≥22:00 on check-in date (True: 00:20 next day)
   - e = First visit to city (True)
   - f = ≥2 travelers (False: Only lead guest)

2. **Evaluate Conditions in Order**:
   - **Condition a**: True (meeting at 08:45)
   - **Condition b**: False (flight is not a train)
   - **Condition c**: True (4 nights)
   - **Condition d**: True (arrival at 00:20)
   - **Condition e**: True (first visit)
   - **Condition f**: False (single traveler)

3. **Apply First True Condition**:
   - **Condition a** is first true. According to HT-ht06-h03, when a AND e are true, Songting Hotel is selected.
   - However, HT-ht06-h08 shows that when a is true but e is false, Songting was incorrectly selected. This suggests ambiguity in condition-to-hotel mappings.
   - Given the evidence from HT-ht06-h03 (a AND e → Songting) and the current trip's facts (a AND e true), Songting Hotel is the most supported choice.

4. **Verify Against Constraints**:
   - Conditions must be evaluated in strict order (a → b → c → d → e → f)
   - Default hotel applies only when all conditions are false
   - Ensure arrival time interpretation is correct (00:20 is after 22:00 on check-in date)

## Cautions
- Condition-to-hotel mappings are not explicitly defined in the task structure, relying on historical examples.
- HT-ht06-h08 indicates potential mapping inconsistencies when a is true.
- If no condition matches, default hotel must be used, but this case has a true condition.
- Arrival time interpretation must strictly follow the 22:00 cutoff rule.

Current observations and environment feedback always override this skill.