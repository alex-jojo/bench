# Hotel Selection Hierarchical Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel based on a hierarchical evaluation of conditions (a > b > c > d > e > f) using trip details and predefined condition-to-hotel mappings.

## Possible Strategies
Evaluate conditions in strict order (a > b > c > d > e > f). For this instance:
1. **Condition a** (meeting before 09:00): False (meeting at 09:00)
2. **Condition b** (train arrival): False (intercity coach)
3. **Condition c** (3+ nights): True (3 nights booked)
4. **Condition d** (arrival after 22:00): True (arrival at 22:00)
5. **Condition e** (first visit): False (returning guest)
6. **Condition f** (2+ travelers): True (2 travelers)

The first true condition is **c** (3+ nights), which maps to a specific hotel. If no explicit mapping exists, apply the default.

## Retrieved Lessons
- **hotel-selection-hierarchical-evaluation**: Conditions must be evaluated in strict order (a > b > c > d > e > f).
- **HT-ht05-h20**: When conditions a, c, d, and f are true, the default hotel (Qinglan) may be used if no explicit mapping exists.
- **HT-ht05-h03**: If condition c (3+ nights) is true, it is a critical determinant for hotel selection.

## Execution Checklist
1. **Parse trip details**: Identify true/false status for conditions a-f.
2. **Evaluate conditions in order**:
   - a: False (meeting at 09:00)
   - b: False (intercity coach)
   - c: True (3 nights booked)
   - d: True (arrival at 22:00)
   - e: False (returning guest)
   - f: True (2 travelers)
3. **Select first true condition**: Condition c (3+ nights) is true.
4. **Map to hotel**: 
   - If condition c maps to a specific hotel (e.g., Hechuan), select it.
   - If no explicit mapping exists, apply the default (Songting Hotel).

## Cautions
- Ensure conditions are evaluated in strict order (a > b > c > d > e > f).
- Arrival times must be interpreted in local time.
- The default hotel (Songting) should only be used if all conditions are explicitly false.
- Explicit condition-to-hotel mappings are required for accurate selection; use the default when mappings are ambiguous.

Current observations and environment feedback always override this skill.