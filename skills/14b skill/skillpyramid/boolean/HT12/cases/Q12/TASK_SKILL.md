# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions (a-f) to determine the contract hotel from four options, following a standardized condition evaluation framework.

## Possible Strategies
1. Evaluate conditions a→b→c→d→e→f in strict order
2. Map the first true condition to its corresponding hotel
3. Apply exclusion rules when specific condition combinations are met
4. Use the default hotel if all conditions are false

## Retrieved Lessons
- **HT-ht12-h11**: Maps condition a (early meeting) to Qinglan Hotel
- **HT-ht12-h15**: Maps condition c (three consecutive nights) to Songting Hotel
- **HT-ht12-h14**: Excludes Qinglan Hotel when both d (late arrival) and e (first visit) are true
- **standardized-condition-evaluation**: Provides reusable logic for sequential condition evaluation

## Execution Checklist
1. Check condition a: Is the first meeting on the morning after check-in strictly before 09:00?
   - True → Select Qinglan Hotel (from HT-ht12-h11)
2. If a is false, check condition b: Is the lead guest's final intercity leg a train?
   - True → Use train-specific hotel mapping
3. If b is false, check condition c: Are there at least three consecutive nights?
   - True → Select Songting Hotel (from HT-ht12-h15)
4. If c is false, check condition d: Is arrival at or after 22:00 on check-in date?
   - True → Proceed to check e and f
5. If d is false, check condition e: Is this the lead guest's first visit?
   - True → Apply HT-ht12-h14 exclusion rules for Qinglan Hotel
6. If e is false, check condition f: Are at least two people traveling?
   - True → Use group travel-specific hotel mapping
7. If all conditions are false, select the default hotel from available options

## Cautions
- Ensure condition evaluation order matches a→b→c→d→e→f strictly
- Verify that all six facts are uniquely distributed across conditions
- Confirm that HT-ht12-h14 exclusion rules only apply when both d and e are true
- Default hotel selection must follow company policy guidelines
- Arrival time comparisons must use local destination time

Current observations and environment feedback always override this skill.