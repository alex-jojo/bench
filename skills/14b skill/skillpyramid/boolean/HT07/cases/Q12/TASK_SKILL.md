# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on company policy, using the evaluation order of three conditions and a default fallback.

## Possible Strategies
Evaluate three ordered conditions using the facts a-f from the task structure. If none apply, use the default Qinglan Hotel. The conditions are:
1. Check if a (meeting before 09:00) AND e (first visit) are both true
2. If not, check if c (3+ nights) AND d (arrival after 22:00) are both true
3. If not, check if b (train arrival) AND f (group size ≥2) are both true
4. If none apply, use Qinglan Hotel as default

## Retrieved Lessons
- HT-ht07-h05: Songting Hotel is selected when a (meeting before 09:00) is true
- HT-ht07-h10: Hechuan Hotel is selected when c (3+ nights) AND d (arrival after 22:00) are true
- HT-ht07-h14: Hechuan Hotel is selected when b (train) AND f (group size ≥2) are true

## Execution Checklist
1. Verify a (meeting starts before 09:00) and e (first visit) are both true
   - If true, select **Songting Hotel**
2. If not, verify c (3+ nights) and d (arrival after 22:00) are both true
   - If true, select **Hechuan Hotel**
3. If not, verify b (train arrival) and f (group size ≥2) are both true
   - If true, select **Hechuan Hotel**
4. If none of the above conditions are true, select **Qinglan Hotel** as default

## Cautions
- Ensure conditions are evaluated in strict order: a AND e → c AND d → b AND f → default
- The default Qinglan Hotel is only used when all three conditions fail
- Arrival time cutoff for d is strictly 22:00 on check-in date
- b is only true for train arrivals (not buses, flights, or cars)

Current observations and environment feedback always override this skill.