# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the first true condition (a-f) in priority order, following the company's travel policy.

## Possible Strategies
1. Evaluate conditions a-f in sequence: a → b → c → d → e → f.
2. Use the first true condition's rule to select the hotel.
3. If no conditions are true, use the default hotel.

## Retrieved Lessons
- **HT-ht09-h08**: Delegates hotel selection to a condition-evaluation skill that checks a-f in order.
- **HT-ht09-h01**: Selects Hechuan Hotel if condition b (train arrival) is true.
- **HT-ht09-h11**: Selects Songting Hotel if condition a (early meeting) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - **False** (meeting at 14:00).
2. **Check condition b**: Final intercity leg is a train.  
   - **False** (flight → metro).
3. **Check condition c**: Booking covers at least three nights.  
   - **False** (one night).
4. **Check condition d**: Arrival at or after 22:00.  
   - **False** (arrival at 20:40).
5. **Check condition e**: First visit to the city.  
   - **False** (lead guest has visited before).
6. **Check condition f**: At least two people on the trip.  
   - **True** (three travelers).

**First true condition is f**. According to the policy, the hotel is determined by the first true condition. Since condition f is true, the default hotel is used (Qinglan Hotel).

## Cautions
- Ensure conditions are evaluated in strict priority order (a → b → c → d → e → f).
- The default hotel (Qinglan Hotel) is used when no conditions are true.
- If the first true condition is not explicitly covered in retrieved skills, use the default.
- Always verify that the selected hotel aligns with the company's policy and available options.