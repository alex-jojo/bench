# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itineraries to select the correct contract hotel based on a structured sequence of conditions (a → b → c → d → e → f), with each condition mapping to a specific hotel option or a default.

## Possible Strategies
1. Parse the trip details to identify which of the six facts (a-f) apply.
2. Evaluate conditions in strict order: a → b → c → d → e → f.
3. Apply the first true condition's associated hotel.
4. Use the default hotel if all conditions are false.

## Retrieved Lessons
- **hotel-selection-condition-evaluation-schema**: Conditions must be evaluated in the strict order a → b → c → d → e → f, with the first true condition determining the hotel.
- **hotel-selection-ordered-condition-evaluation**: The default hotel is only used when all six conditions are explicitly false.
- **HT-ht03-h03**: When e (first visit) and d (arrival after 22:00) are both true, the hotel mapping must be verified against historical feedback to avoid incorrect selections.
- **HT-ht03-h06**: When a (early meeting) is true, the hotel associated with a must be selected, and incorrect labels (e.g., Hechuan Hotel) must be ruled out.
- **HT-ht03-h05**: When a is true, Qinglan Hotel is explicitly excluded as the correct option.

## Execution Checklist
1. **Check Condition a**: Does the first meeting after check-in start strictly before 09:00?  
   - *In this case*: Meeting starts at 09:10 → **False**.
2. **Check Condition b**: Is the lead guest’s final intercity leg a train (not bus, flight, or car)?  
   - *In this case*: Arrived by train → **True**.  
   - *Select the hotel associated with condition b*.
3. **If b is false**, evaluate **Condition c**: Does the booking include at least three consecutive nights?  
   - *In this case*: 5 consecutive nights → **True**, but b is already true.
4. **If c is false**, evaluate **Condition d**: Is arrival at or after 22:00 on the check-in date?  
   - *In this case*: Arrival at 21:15 → **False**.
5. **If d is false**, evaluate **Condition e**: Is this the lead guest’s first visit?  
   - *In this case*: Yes → **True**, but b is already true.
6. **If e is false**, evaluate **Condition f**: At least two people on the trip?  
   - *In this case*: Traveling alone → **False**.
7. **If all conditions are false**, apply the default hotel.

## Cautions
- Ensure conditions are evaluated in the strict order a → b → c → d → e → f. Reordering may lead to incorrect selections.
- The default hotel is only used when **all six conditions are false**.
- Historical feedback (e.g., HT-ht03-h06) shows that incorrect labels (e.g., Hechuan Hotel) must be avoided for certain conditions.
- When multiple facts (e.g., e and d) are true, prioritize the condition evaluated first in the sequence.

Current observations and environment feedback always override this skill.