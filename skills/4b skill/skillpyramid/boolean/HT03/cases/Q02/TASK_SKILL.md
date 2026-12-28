# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions related to arrival time, meeting times, and trip details.

## Possible Strategies
1. Evaluate conditions a (meeting before 09:00), b (train arrival), c (three nights), d (arrival after 22:00), e (first visit), and f (at least two travelers) in order.
2. Use the first true condition to determine the hotel. If all three conditions (a, b, c) are false, use the default.

## Retrieved Lessons
- **HT-ht03-h10**: Select Songting Hotel if the lead guest arrives by train (condition b) and arrives after 22:00 (condition d).
- **HT-ht03-h16**: Select Hechuan Hotel if the lead guest's first meeting starts at 08:59 (condition a) or if condition b (train arrival) is true.
- **HT-ht03-h17**: Evaluate conditions in order, delegating to train-arrival-songting-selection if condition b is true.
- **HT-ht03-h07**: Prioritize condition b (train arrival) or a (meeting before 09:00) as the first true condition.
- **train-arrival-hotel-selection**: Use train-arrival-songting-selection if condition b is true.
- **train-arrival-songting-selection**: Select Songting Hotel if condition b is true and it is the first true condition.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00?  
   - **False** (meeting at 14:00).
2. **Check condition b**: Final intercity leg is a train?  
   - **False** (flight followed by metro).
3. **Check condition c**: Booking covers three nights?  
   - **False** (one night).
4. **Check condition d**: Arrival at or after 22:00?  
   - **False** (arrival at 20:40).
5. **Check condition e**: First visit to the city?  
   - **True**.
6. **Check condition f**: At least two travelers?  
   - **True**.

Since conditions a, b, c are false, use the default. The default is determined by the first true condition among e and f. Since e (first visit) is true, the default is **Hechuan Hotel**.

## Cautions
- Ensure all conditions are evaluated in order (a → b → c → d → e → f).
- If the default is not explicitly defined, prioritize the first true condition among e and f.
- All hotels are within budget, so the default is chosen based on the first true condition.