# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the lead guest's travel mode (train) and first-time visit status, applying company policy for train arrivals.

## Possible Strategies
1. Check if the lead guest arrives by train (condition b). If true, select Yunbo Hotel.
2. If train arrival is not the first true condition, evaluate other conditions in order (a, c, d, e, f) to determine the hotel.

## Retrieved Lessons
- **train-arrival-to-yunbo-hotel**: Select Yunbo Hotel specifically when the lead guest arrives by train (condition b is true).
- **HT-ht08-h18**: When condition b is true (train arrival), delegate to the train-arrival-to-yunbo-hotel skill.
- **HT-ht08-h10**: If train arrival is false, check first-time visit (e) and arrival time (d) for Hechuan Hotel selection.

## Execution Checklist
1. **Check condition b (train arrival)**: 
   - The lead guest's intercity leg is a high-speed train → condition b is true.
2. **Delegate to train-arrival-to-yunbo-hotel skill**:
   - This skill prioritizes Yunbo Hotel for train arrivals, overriding other conditions.
3. **Verify group size (f)**: 
   - The party has 3 travelers (including the lead guest) → condition f is true, but this does not affect the train-arrival decision.
4. **Check arrival time (d)**: 
   - Arrival is at 20:40 (before 22:00) → condition d is false, so it does not override the train-arrival rule.
5. **Confirm first-time visit (e)**: 
   - The lead guest is visiting for the first time → condition e is true, but this is secondary to condition b.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f). Prioritize train arrival (condition b) if true.
- Train arrivals (condition b) override all other conditions, including first-time visit (e) and arrival time (d).
- If the lead guest arrives by train, the hotel is always Yunbo Hotel, regardless of other factors.
- If condition b is false, evaluate other conditions sequentially, but train-arrival-to-yunbo-hotel is not applicable.