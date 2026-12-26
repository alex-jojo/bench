# Business Travel Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) in sequence to select a contract hotel from four options, using the first true condition or a default if none apply.

## Possible Strategies
1. Parse trip details to identify which of the six conditions (a-f) are true
2. Evaluate conditions in strict order (a → f)
3. Select the hotel mapped to the first true condition
4. Use the default hotel if no conditions are true

## Retrieved Lessons
- From hotel-selection-protocol: Conditions must be evaluated in strict order (a → f), with the first true condition determining the hotel choice
- From HT-ht01-h07: When a (early meeting) and e (first visit) are both true, the hotel mapping may require re-evaluation if previous selections were incorrect
- From HT-ht01-h05: When a (early meeting) and f (group travel) are both true, Qinglan Hotel is selected

## Execution Checklist
1. **Check condition a**: Is the first meeting after check-in before 09:00? 
   - In this case: Yes (08:30 meeting)
   - If true, select the hotel mapped to condition a (Qinglan Hotel based on HT-ht01-h05)

2. **If a is false**, check condition b: Is the final intercity leg a train?
   - In this case: Yes (high-speed train)
   - If true, check if condition c (≥3 nights) is also true
     - In this case: No (only 1 night)

3. **If b and c are false**, check condition d: Is arrival at or after 22:00 on check-in date?
   - In this case: No (arrival at 19:30)

4. **If d is false**, check condition e: Is this the lead guest's first visit?
   - In this case: Yes
   - If true, check if condition f (≥2 travelers) is also true
     - In this case: Yes (2 travelers)

5. **If e and f are false**, apply default hotel selection

6. **Final Decision**:
   - Since condition a is true (early meeting), select Qinglan Hotel based on HT-ht01-h05 pattern (a AND f → Qinglan)

## Cautions
- Strictly follow condition evaluation order (a → f)
- Verify arrival times are in local time
- Default hotel should only be used when all conditions are explicitly false
- Hotel-to-condition mappings may require re-evaluation based on feedback

Current observations and environment feedback always override this skill.