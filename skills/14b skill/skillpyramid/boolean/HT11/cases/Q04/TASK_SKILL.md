# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (a-f) in order to select a contract hotel from four options, defaulting to Qinglan Hotel if no conditions match.

## Possible Strategies
Evaluate conditions in strict order (a → f) using the lead guest's travel context, including meeting time, arrival time, intercity travel method, visit status, stay duration, and group size. Apply the first true condition's hotel mapping or use Qinglan Hotel as the default.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Conditions must be evaluated in sequence (a → f), with the first true condition determining the hotel. Qinglan Hotel is the fallback if all conditions are false.
- **HT-ht11-abstract-decision-tree**: Conditions may involve combinations of facts (e.g., a AND e), but the first true condition in the order a → f takes precedence.
- **HT-ht11-h12**: When **a = true** (meeting before 09:00) and **d = true** (arrival after 22:00), Hechuan Hotel is selected. However, if **a = true** alone, the hotel associated with **a** is chosen, potentially overriding other conditions.
- **HT-ht11-h05**: When **a = true** (meeting before 09:00) and **c = false** (stay < 3 nights), the hotel associated with **a** (likely Qinglan Hotel) is selected, overriding other conditions.

## Execution Checklist
1. **Parse trip details**:
   - Check-in date, arrival time, meeting time, intercity travel method, stay duration, and group size.
2. **Evaluate condition a**:
   - Meeting starts strictly before 09:00 on the morning after check-in.
   - In this case, the meeting is at **08:45**, so **a = true**.
3. **If a is true**, select the hotel mapped to **a** (likely Hechuan or Qinglan Hotel based on retrieved skills).
   - **HT-ht11-h12** suggests Hechuan Hotel when **a** is true.
   - **HT-ht11-h05** suggests Qinglan Hotel when **a** is true and **c = false**.
   - Since **c = false** (stay is 1 night), Qinglan Hotel is a possible candidate.
4. **If a is false**, proceed to evaluate **b** (intercity travel method), then **c** (minimum 3 nights), etc.
5. **If all conditions are false**, select **Qinglan Hotel** as the default.

## Cautions
- Must strictly follow the condition evaluation order (a → f).
- Local time zones must be considered for arrival/departure times.
- The mapping of conditions to hotels (e.g., **a → Qinglan** or **a → Hechuan**) may vary based on historical submissions, requiring careful validation.
- Default to Qinglan Hotel only when all conditions explicitly evaluate to false.

Current observations and environment feedback always override this skill.