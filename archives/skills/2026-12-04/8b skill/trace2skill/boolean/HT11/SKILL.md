# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Extract facts**: Check-in date, meeting time, intercity transport type, group size, and visit history.
2. **Evaluate conditions in order**: 
   - **Condition a**: Confirm meeting starts strictly before 09:00 (e.g., 08:59 = true).
   - **Condition b**: Check if lead guest’s final leg is a train (true) or coach/flight/car (false).
   - **Condition c**: Verify ≥3 consecutive booked nights.
3. **Select hotel**: Use first true condition’s mapping. If all false, default to Songting Hotel.
4. **Apply fallbacks**: If a/b/c fail, use d (arrival ≥22:00), e (first visit), or f (≥2 people) to refine selection.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Mapping & Facts
- **Conditions**: a (meeting before 09:00), b (train arrival), c (≥3 nights), d (arrival ≥22:00), e (first visit), f (≥2 people)
- **Evaluation Order**: Always check a → b → c. If all false, use default (Songting Hotel). Apply d, e, f only if prior conditions fail.
- **Time Rules**: a = 08:59 (true), 09:00 (false); d = 22:00 or later (true), 21:59 (false)
- **Transportation**: b = true for train (high-speed/conventional); false for coach/flight/car

## References
Consult a linked note when its description applies to the trip.

[Condition Rules](references/condition-rules.md) | Detailed guidelines for evaluating a-f conditions, time thresholds, and travel mode checks.


## File references/condition-rules.md

## Condition Evaluation Rules
1. **Order**: Always check a → b → c. Example: If a is true, skip b/c.
2. **Time Cutoff**: For d, 22:00 is inclusive (e.g., 22:00 or 00:20 next day). Arrival before 22:00 (e.g., 21:59) is false.
3. **Travel Mode**: For b, train (high-speed or conventional) = true; coach/flight/car = false.
4. **Night Count**: For c, ensure ≥3 consecutive booked nights.
5. **Fallbacks**: d, e, f apply only if a-c fail. Default (Songting Hotel) is final fallback.

