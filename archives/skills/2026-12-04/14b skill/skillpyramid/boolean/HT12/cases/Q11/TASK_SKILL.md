# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel for a business trip based on the company's travel policy by evaluating conditions a-f in priority order.

## Possible Strategies
Evaluate conditions a-f sequentially using the standardized condition evaluation logic. If condition e (first visit) is true and no exclusion rules apply, select the mapped hotel. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **standardized-condition-evaluation**: Evaluates conditions a-f in priority order, selecting the first true condition's mapped hotel or default if none apply.
- **HT-ht12-h14**: Excludes Qinglan Hotel when both d (late arrival) and e (first visit) are true.
- **HT-ht12-h05**: Handles scenarios where all conditions are false by selecting the default hotel.

## Execution Checklist
1. Parse trip details to identify condition truth values:
   - a = false (meeting starts at 09:30, which is not before 09:00)
   - b = false (arrival by flight, not train)
   - c = false (stay is one night, not three+ nights)
   - d = false (arrival at 19:30, before 22:00)
   - e = true (first visit to the city)
   - f = false (only lead guest traveling)
2. Evaluate conditions in order a→b→c→d→e→f.
3. Since e is the first true condition, check if any exclusion rules apply:
   - HT-ht12-h14 excludes Qinglan Hotel only when **both** d and e are true. Here, d is false, so exclusion does not apply.
4. Select the hotel mapped to condition e. Based on retrieved examples (e.g., HT-ht12-h08), e is mapped to **Qinglan Hotel**.
5. If no exclusion applies and the mapping is valid, select Qinglan Hotel.

## Cautions
- Condition-to-hotel mappings are not explicitly defined in the task description, so assumptions may be required.
- The default hotel is only used when all conditions are false, which is not the case here.
- Ensure that exclusion rules (e.g., HT-ht12-h14) are applied only when their specific conditions are met.

Current observations and environment feedback always override this skill.