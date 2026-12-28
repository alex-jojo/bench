# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on business trip conditions, prioritizing the first true condition (a, b, c, d, e, f) in order. If none apply, use the default.

## Possible Strategies
1. Check condition a (meeting before 09:00 on day after check-in). If true, select Qinglan Hotel.
2. If a is false, check condition b (train arrival). If true, select Yunbo Hotel.
3. If b is false, check condition c (three consecutive nights). If true, select Hechuan Hotel.
4. If c is false, check condition d (arrival after 22:00). If true, select Songting Hotel.
5. If d is false, check condition e (first visit). If true, select Songting Hotel.
6. If e is false, check condition f (at least two people). If true, select Hechuan Hotel.
7. If none apply, default to Songting Hotel.

## Retrieved Lessons
- **HT-ht01-h03**: Use Qinglan Hotel when condition a (meeting before 09:00) is true.
- **HT-ht01-h20**: Use Hechuan Hotel when condition c (three nights) is true and condition b (train) is false.
- **hotel-selection-train-arrival**: Use Yunbo Hotel when condition b (train) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on day after check-in?  
   - If true → Select **Qinglan Hotel**.
2. **Check condition b**: Final intercity leg is a train?  
   - If true → Select **Yunbo Hotel**.
3. **Check condition c**: Booking covers three consecutive nights?  
   - If true → Select **Hechuan Hotel** (unless condition b is true).
4. **Check condition d**: Hotel arrival after 22:00 on check-in date?  
   - If true → Select **Songting Hotel**.
5. **Check condition e**: First visit to destination?  
   - If true → Select **Songting Hotel**.
6. **Check condition f**: At least two people on trip?  
   - If true → Select **Hechuan Hotel**.
7. **Default**: Select **Songting Hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).  
- Ensure all facts are applied correctly to avoid conflicts.  
- If multiple conditions are true, the first one in the sequence takes precedence.  
- The lead guest's travel mode (coach, train, etc.) directly affects condition b.  
- Arrival time and meeting time must strictly match the cutoff times (e.g., 08:59 is true for condition a).  
- The default (Songting Hotel) is only used when none of the conditions apply.