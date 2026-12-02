

## Hotel Selection Conditions

1. **Condition A**: If a meeting starts strictly before 09:00 on the morning after check-in (a = true), select **Songting Hotel**.
2. **Condition D**: If arrival is at or after 22:00 on check-in date (d = true), select **Yunbo Hotel**.
3. **Condition B**: If final intercity leg is a train (b = true), select **Hechuan Hotel**.
4. **Traveler Count Rule**: If trip includes ≥2 people (f = true), select **Hechuan Hotel**.
5. **Default**: For all other cases, select **Qinglan Hotel**.

## Condition Evaluation Order
Always evaluate conditions in this strict sequence: a → b → c → d → e → f. Select the first true condition. If all are false, use the default hotel.

## Temporal Condition Clarifications
For condition a: The meeting date is the morning **after** check-in. Any time ≥09:00 on that day makes a=false.
For condition d: 22:00 on check-in date is the cutoff. Arrivals at 22:00 or later (including 00:20 next day) make d=true.

## Critical Edge Cases
When evaluating arrival times (d), always use check-in date as reference. For condition a, the meeting date is explicitly the day after check-in, not the check-in day itself.
