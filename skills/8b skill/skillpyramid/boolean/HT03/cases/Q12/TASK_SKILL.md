# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on trip conditions and company policy using a prioritized evaluation of conditions a, b, c, and default options.

## Possible Strategies
1. Evaluate conditions in order: a (meeting timing) → b (train arrival) → c (stay duration)
2. Use condition-specific overrides from retrieved skills
3. Apply default selection if all conditions are false

## Retrieved Lessons
- When condition **a** (meeting before 09:00) is true, **Songting Hotel** is the correct selection (HT-ht03-h09)
- When condition **b** (train arrival) is true, **Yunbo Hotel** is typically selected, but **a** takes priority if true
- **Qinglan Hotel** is ruled out for train arrivals (HT-ht03-h14)
- **Yunbo Hotel** is ruled out for early meetings (HT-ht03-h15)

## Execution Checklist
1. Check if **a** is true (meeting at 08:30):
   - Yes → Select **Songting Hotel**
2. If **a** is false, check **b** (train arrival):
   - Yes → Select **Yunbo Hotel**
3. If **b** is false, check **c** (3+ nights):
   - Yes → Select **Hechuan Hotel**
4. If all conditions false, select **Qinglan Hotel** as default

## Cautions
- Always prioritize **a** over **b** when both are true
- Verify arrival timing against 22:00 cutoff for condition d
- Ensure trip duration meets condition c requirements
- Account for first-time visitor status (condition e) when evaluating options

Current observations and environment feedback always override this skill.