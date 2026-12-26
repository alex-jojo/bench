# Hotel Selection Based on Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel for a business trip based on six priority conditions evaluated in order. The first true condition determines the hotel, or the default is used if none are met.

## Possible Strategies
1. **Evaluate conditions in strict priority order**: a → b → c → d → e → f.
2. **Use condition-specific rules**:
   - **Condition a**: Meeting starts before 09:00 on the morning after check-in.
   - **Condition b**: Train arrival (not coach, car, or flight).
   - **Condition c**: 3+ consecutive nights.
   - **Condition d**: Arrival at or after 22:00 on check-in date.
   - **Condition e**: First visit to the city.
   - **Condition f**: At least two people on the trip.
3. **Apply default** if all conditions are false.

## Retrieved Lessons
- **HT-ht12-h01**: Select Songting Hotel if condition a is true (meeting before 09:00).
- **HT-ht12-h12**: Select Songting Hotel if condition a is true.
- **HT-ht12-h15**: Select Songting Hotel if condition b (train arrival) is true.
- **HT-ht12-h19**: Select Songting Hotel if conditions d (arrival after 22:00) and c (3+ nights) are true, and f (at least two people) is false.
- **ConditionEvaluator**: Ensures conditions are checked in strict priority order.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.
   - **True**: Select Songting Hotel (per HT-ht12-h01, HT-ht12-h12).
   - **False**: Proceed to check condition b.
2. **Check condition b**: Train arrival (not coach, car, or flight).
   - **True**: Select Songting Hotel (per HT-ht12-h15).
   - **False**: Proceed to check condition c.
3. **Check condition c**: Booking covers at least 3 consecutive nights.
   - **True**: Proceed to check condition d.
   - **False**: Proceed to check condition e.
4. **Check condition d**: Arrival at or after 22:00 on check-in date.
   - **True**: Select Songting Hotel (per HT-ht12-h19 if f is false).
   - **False**: Proceed to check condition e.
5. **Check condition e**: First visit to the city.
   - **True**: Select Qinglan Hotel.
   - **False**: Proceed to check condition f.
6. **Check condition f**: At least two people on the trip.
   - **True**: Select Yunbo Hotel.
   - **False**: Use default (Qinglan Hotel).

## Cautions
- **Strict priority order**: Conditions must be evaluated in sequence (a → b → c → d → e → f). Do not skip or reorder.
- **Transport type for condition b**: Only train arrivals (not coach, car, or flight) trigger condition b.
- **Arrival time for condition d**: Arrival must be at or after 22:00 on the check-in date.
- **Lead guest alone**: Since the trip has only one person (f is false), condition f is false. This affects condition d and HT-ht12-h19.
- **Default hotel**: Use only if all conditions are false (e.g., Qinglan Hotel).

Current observations and environment feedback always override this skill.