# Hotel Selection Conditional Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on the company's travel policy conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply the default selection.

## Possible Strategies
Evaluate conditions in strict order: a (meeting time) → b (intercity train) → c (3+ nights). Select the hotel mapped to the first true condition. If all are false, use the default hotel.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Provides the core conditional evaluation framework.
- **HT-ht04-h12**: Demonstrates arrival time evaluation patterns and default hotel implications.
- **HT-ht04-h14**: Confirms Hechuan Hotel is incorrect when condition b (train) is true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - *Current case*: Meeting at 14:00 → **a = false**.

2. **Check condition b**: Final intercity leg is a train (high-speed or conventional).  
   - *Current case*: High-speed train used → **b = true**.

3. **If b is true**, select the hotel mapped to condition b.  
   - *Current case*: HT-ht04-h14 confirms **Hechuan Hotel is incorrect** when b is true.  
   - *Inferred mapping*: Qinglan Hotel is likely the correct selection for condition b.

4. **If b is false**, evaluate condition c: Booking covers at least 3 consecutive nights.  
   - *Current case*: Only 1 night → **c = false**.

5. **If all conditions are false**, apply the default hotel.  
   - *Current case*: b is true → **default not used**.

## Cautions
- Must strictly follow condition evaluation order (a → b → c).
- Must interpret local time correctly for arrival cutoff (22:00).
- Must distinguish intercity transport (train) from local transfers (metro).
- Default hotel mapping is unclear but likely not Hechuan Hotel (based on HT-ht04-h12).

Current observations and environment feedback always override this skill.