# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate contract hotel for a business trip itinerary based on condition-to-hotel mappings, using structured evaluation logic.

## Possible Strategies
Evaluate conditions in the order of d (arrival after 22:00), e (first visit), and c (three consecutive nights). Map the first true condition to a hotel, or use the default if all are false.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: Maps condition d (arrival after 22:00) to Yunbo Hotel.
- **HT-ht10-h07**: Maps conditions c (three consecutive nights) and e (first visit) to Qinglan Hotel.
- **HT-ht10-h12**: Maps condition b (train arrival) to Yunbo Hotel.

## Execution Checklist
1. **Check condition d**: Determine if arrival time is at or after 22:00 on the check-in date.
   - *Current Observation*: Arrival at 20:40 → **False**
2. **Check condition e**: Determine if this is the lead guest's first visit to the city.
   - *Current Observation*: Lead guest has visited before → **False**
3. **Check condition c**: Determine if the booking covers at least three consecutive nights.
   - *Current Observation*: Trip covers one night → **False**
4. **Default Hotel**: If all conditions are false, select the default hotel.
   - *Default*: Hechuan Hotel (based on HT-ht10-h05)

## Cautions
- The default hotel selection depends on unobserved condition mappings; ensure all facts are correctly evaluated.
- Conditions must be evaluated in the strict order: d → e → c → default.
- This skill assumes the default hotel is Hechuan Hotel based on historical data but may need adjustment if explicit default rules are provided.

Current observations and environment feedback always override this skill.