# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel for a business trip based on the lead guest's arrival method, meeting time, and other conditions.

## Possible Strategies
Evaluate the conditions in order: a (meeting time), b (train arrival), c (booking duration), d (arrival time), e (first visit), and f (number of travelers). Use the first true condition to select the hotel. If no conditions are true, use the default.

## Retrieved Lessons
- **HT-ht04-h04**: When the lead guest arrives by train (b is true), the hotel is **Yunbo Hotel**.
- **HT-ht04-h05**: If the lead guest arrives by train (b is true) and the arrival time is after 22:00 (d is true), the default applies, selecting **Yunbo Hotel**.
- **HT-ht04-h15**: Condition b (train arrival) takes precedence over other conditions when true.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the day after check-in. If true, select hotel based on meeting timing.
2. **Check condition b**: Lead guest arrives by train. If true, select **Yunbo Hotel**.
3. **Check condition c**: Booking covers at least three nights. If true, select hotel based on duration.
4. **Check condition d**: Arrival time is at or after 22:00 on check-in date. If true, use default.
5. **Check condition e**: First visit to the city. If true, adjust selection.
6. **Check condition f**: At least two travelers. If true, adjust selection.

## Cautions
- Ensure arrival time meets the 22:00 cutoff if condition d is true.
- Prioritize condition b (train arrival) when true, as it overrides other conditions.
- If the first true condition is a (meeting time), select a hotel that accommodates early check-ins.
- The default (Qinglan Hotel) is used if all conditions are false, but this scenario uses condition b.