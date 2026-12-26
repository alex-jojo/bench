# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip conditions against company policy to select the correct contract hotel from four options.

## Possible Strategies
1. Parse trip details and map to conditions a-f
2. Evaluate conditions in strict order (a → f) per policy rules
3. Select hotel based on first matching condition or default

## Retrieved Lessons
- **hotel-selection-protocol**: Evaluates conditions in sequence to select hotel
- **HT-abstract-hotel-selection**: Abstract protocol for hotel selection based on conditions
- **HT-ht01-h07**: Handles arrival time and meeting schedule evaluation

## Execution Checklist
1. **Check Condition a**: Meeting starts before 09:00 on morning after check-in
   - TRUE: Meeting at 08:45 → Condition a is true
2. **Check Condition b**: Final intercity leg is a train
   - FALSE: Final leg is a flight (not a train)
3. **Check Condition c**: Stay includes ≥3 consecutive nights
   - FALSE: Stay is only one night
4. **Check Condition d**: Arrival at or after 22:00 on check-in date
   - FALSE: Arrival at 20:40
5. **Check Condition e**: First visit to destination
   - FALSE: Lead guest has visited before
6. **Check Condition f**: ≥2 travelers
   - FALSE: Only lead guest is traveling

Since **Condition a is the first true condition**, the hotel associated with Condition a must be selected. Based on retrieved skill **HT-ht01-h05**, when Condition a is true (meeting before 09:00) and Condition f is true (≥2 travelers), **Qinglan Hotel** is selected. Although Condition f is false in this case, the mapping of Condition a to **Qinglan Hotel** is consistent with the pattern in retrieved skills.

## Cautions
- Conditions must be evaluated in strict sequence (a → f)
- Default hotel is only used when all conditions are false
- Must ensure proper mapping of conditions to hotel options
- Historical feedback indicates Hechuan Hotel may not align with Condition a in some cases

Current observations and environment feedback always override this skill.