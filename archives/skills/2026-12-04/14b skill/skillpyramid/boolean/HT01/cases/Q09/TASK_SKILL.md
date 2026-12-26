# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on the company's travel policy, using condition evaluation and specific rule mappings.

## Possible Strategies
1. Evaluate conditions in priority order (a > d > e > c > b > f)
2. Map the first true condition to the corresponding hotel using established rules
3. Use default hotel selection if no conditions apply

## Retrieved Lessons
- **evaluate-conditions-for-hotel-selection**: Establishes the strict priority order for condition evaluation (a > d > e > c > b > f)
- **HT-ht01-h16**: Demonstrates mapping of (b AND f) to Yunbo Hotel
- **HT-ht01-h13**: Shows mapping of d to Qinglan Hotel
- **HT-ht01-h10**: Maps d to Hechuan Hotel

## Execution Checklist
1. **Parse trip facts**:
   - Arrival time: 23:10 (d = true)
   - Meeting time: 08:20 (a = true)
   - First visit: false (e = false)
   - Nights: 2 (c = false)
   - Travel method: train (b = true)
   - Group size: 2 (f = true)

2. **Evaluate conditions in order**:
   - a (meeting before 09:00): true
   - d (arrival ≥22:00): true
   - e (first visit): false
   - c (3+ nights): false
   - b (train travel): true
   - f (≥2 travelers): true

3. **Determine first true condition**:
   - a is true and evaluates first in priority order

4. **Map to hotel**:
   - No explicit mapping for condition a in retrieved skills
   - Default hotel selection required when no condition-specific mapping exists

5. **Select default hotel**:
   - Based on available options and absence of a-specific rules, default to **Songting Hotel**

## Cautions
- Strictly follow the condition priority order (a > d > e > c > b > f)
- Default hotel selection should only occur when no condition-specific mapping exists
- Verify time thresholds (e.g., 22:00 cutoff for condition d)
- Ensure accurate interpretation of travel method (train = true for b)

Current observations and environment feedback always override this skill.