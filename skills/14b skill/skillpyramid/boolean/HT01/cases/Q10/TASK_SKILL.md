# Hotel Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection based on company policy conditions (a-f), evaluating in sequence to determine the first applicable condition and mapping to the corresponding hotel option.

## Possible Strategies
1. Parse trip details to determine truth values of conditions a-f
2. Evaluate conditions in strict order (a → f) to find the first true condition
3. Map the first true condition to the corresponding hotel option
4. If all conditions are false, apply the predefined default hotel selection

## Retrieved Lessons
- From hotel-selection-protocol: Conditions a-f must be evaluated in sequence with strict priority order
- From HT-ht01-h03: When b (train arrival) AND c (≥3 nights) are true, Hechuan Hotel is not the correct choice
- From HT-ht01-h10: When b (train) AND d (arrival ≥22:00) are true, Hechuan Hotel is the correct choice
- From HT-ht01-h09: When b (train), d (arrival ≥22:00), and c (≥3 nights) are all true, Qinglan Hotel is the correct choice

## Execution Checklist
1. **Parse trip details**:
   - Check if meeting starts before 09:00 on the day after check-in (condition a)
   - Check if final intercity leg is a train (condition b)
   - Check if stay includes ≥3 consecutive nights (condition c)
   - Check if arrival is at or after 22:00 on check-in date (condition d)
   - Check if first visit to destination (condition e)
   - Check if ≥2 travelers (condition f)

2. **Evaluate conditions in order**:
   - **Condition 1**: a AND e (meeting before 09:00 AND first visit)
   - **Condition 2**: b AND c (train arrival AND ≥3 nights)
   - **Condition 3**: d OR f (arrival ≥22:00 OR ≥2 travelers)

3. **Map conditions to hotels**:
   - If **Condition 1** is true → Select hotel mapped to this condition
   - If **Condition 2** is true → Select hotel mapped to this condition (avoid Hechuan Hotel as per HT-ht01-h03)
   - If **Condition 3** is true → Select hotel mapped to this condition
   - If **all conditions are false** → Apply default hotel selection

4. **Final decision**:
   - In this case:
     - Condition a: False (meeting starts at 09:10)
     - Condition b: True (train arrival)
     - Condition c: True (5 nights ≥3)
     - Condition d: False (arrival at 21:15)
     - Condition e: True (first visit)
     - Condition f: False (traveling alone)
   - **Condition 2 (b AND c)** is the first true condition
   - Based on HT-ht01-h03, Hechuan Hotel is not the correct choice for this condition
   - From HT-ht01-h09, Qinglan Hotel is associated with b, c, and d being true
   - Since d is false here, but b and c are true, Qinglan Hotel is the most consistent mapping based on available data

## Cautions
- Must ensure correct interpretation of time thresholds (e.g., 22:00 cutoff for condition d)
- Must correctly identify which of the six facts (a-f) apply to the current trip
- Must follow strict order of condition evaluation as specified in the task structure
- Hotel-to-condition mappings are not explicitly defined in the task, so rely on historical data and retrieved skills for inference
- If condition-to-hotel mapping is unclear, default hotel should be used as a fallback

Current observations and environment feedback always override this skill.