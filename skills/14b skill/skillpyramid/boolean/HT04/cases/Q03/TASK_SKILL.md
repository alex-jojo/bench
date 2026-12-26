# Hotel Selection Based on Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional Hotel Selection based on travel policy rules involving arrival time, travel method, stay duration, and visit status.

## Possible Strategies
Evaluate three ordered conditions (a, b, c) in sequence, with the first true condition determining the hotel. If all conditions are false, apply the default selection.

## Retrieved Lessons
- **hotel-selection-conditional-framework**: Provides the core logic for evaluating conditions in sequence.
- **HT-ht04-abstract**: Offers the foundational structure for hotel selection based on conditional rules.
- **HT-ht04-h03**: Demonstrates how to handle arrival time comparisons and consecutive nights.
- **HT-ht04-h12**: Clarifies that when all conditions are false, the default hotel is selected (likely Hechuan Hotel).

## Execution Checklist
1. **Parse trip itinerary** for key facts: 
   - Check-in date and arrival time (19:30, d = false)
   - Meeting time (09:30, a = false)
   - Stay duration (3 consecutive nights, c = true)
   - Travel method (flight, b = false)
   - Visit status (first visit, e = true)
   - Guest count (1 person, f = false)

2. **Evaluate conditions in order**:
   - **Condition a**: Meeting starts before 09:00? False (09:30).
   - **Condition b**: Final intercity leg is a train? False (flight).
   - **Condition c**: Stay includes at least 3 consecutive nights? True (3 nights).

3. **Select hotel**:
   - Since **Condition c** is the first true condition, select the hotel mapped to it. Based on retrieved skills, **Qinglan Hotel** is likely the correct choice for condition c (as inferred from HT-ht04-h05).

4. **Default hotel** (if all conditions false): Hechuan Hotel (from HT-ht04-h12).

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c).
- Verify that each of the six facts is used exactly once across the three conditions.
- Confirm that the default hotel is only used when all three conditions are explicitly false.
- The exact mapping of conditions to hotels may vary; rely on retrieved lessons for guidance.

Current observations and environment feedback always override this skill.