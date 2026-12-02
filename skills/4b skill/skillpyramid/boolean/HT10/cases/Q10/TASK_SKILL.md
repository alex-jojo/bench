# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the company's travel policy, considering arrival time, transportation mode, and trip duration.

## Possible Strategies
Evaluate the three conditions in order (a, b, c). If all are false, apply the default based on the remaining facts (d, e, f). The default is determined by the company's untested policy, which may prioritize factors like arrival timing, first-time visits, or group size.

## Retrieved Lessons
- HT-ht10-h19: When the default is applied (all conditions a, b, c false), the hotel is determined by d, e, f. In this case, d is false (arrival before 22:00), e is false (not first visit), and f is true (multiple guests).
- HT-ht10-h13: When all conditions are false, the default is determined by d, e, f. In this case, the correct hotel is likely Yunbo Hotel, but this is speculative without explicit rules.
- HT-ht10-h03: If condition b (train arrival) is true, the hotel is Yunbo. However, in this case, the lead guest arrived by flight, so b is false.
- HT-ht10-h09: If condition a (meeting before 09:00) is true, the hotel is Yunbo. However, the meeting is at 14:00, so a is false.

## Execution Checklist
1. **Check Conditions in Order**: 
   - **a**: Meeting starts before 09:00 on the day after check-in. The meeting is at 14:00, so a is false.
   - **b**: Lead guest's final intercity leg is by train. The route is a flight, so b is false.
   - **c**: Booking covers at least three consecutive nights. The trip is one night, so c is false.
2. **Apply Default**: All conditions are false, so the default is applied. The default is determined by d, e, f:
   - **d**: Arrival at 20:40 (before 22:00) → d is false.
   - **e**: Lead guest has visited the city before → e is false.
   - **f**: Three travelers → f is true.
3. **Determine Hotel**: The default is applied, but the exact mapping to hotels is unclear. Based on retrieved skills, the hotel is likely **Yunbo Hotel** when f is true and d, e are false, but this is speculative.

## Cautions
- Ensure all conditions are evaluated in order. Default selection may depend on unexplicitly defined factors.
- The company's policy for the default condition is not explicitly defined, so cross-verify with available hotel policies.
- The correct hotel may depend on additional factors not specified in the task.