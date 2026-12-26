# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions (a-f) in sequence to select the appropriate contract hotel from four options.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c → d → e → f
2. Select hotel mapped to the first true condition
3. Use default if no conditions are true

## Retrieved Lessons
- HT-ht02-h14: Hechuan Hotel is selected when condition b (train arrival) is true and no higher-priority conditions apply
- HT-ht02-h17: Yunbo Hotel is selected when condition d (arrival after 22:00) is the first true condition
- HT-ht02-h01: Qinglan Hotel is mapped to condition a (early meeting)

## Execution Checklist
1. Check if condition a is true: Meeting starts before 09:00 on day after check-in
   - False (meeting starts at 09:30)
2. Check if condition b is true: Lead guest arrives via intercity train
   - True (high-speed train is final intercity leg)
3. Since condition b is true and no higher-priority conditions are true, select Hechuan Hotel
4. Verify no conflicting conditions are true:
   - Condition c: False (only one night stay)
   - Condition d: False (arrival at 19:30 < 22:00)
   - Condition e: False (not first visit)
   - Condition f: False (only one person)

## Cautions
- Must strictly follow a→b→c→d→e→f evaluation order
- Confirm condition b applies only to intercity trains (not local transfers)
- Default hotel selection is not needed in this case
- Verify no higher-priority conditions override condition b

Current observations and environment feedback always override this skill.