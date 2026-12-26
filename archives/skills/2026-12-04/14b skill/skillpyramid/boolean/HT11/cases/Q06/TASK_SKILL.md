# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (a-f) in order to select a contract hotel based on the company's travel policy, using the first true condition's mapping or default to Qinglan Hotel if all conditions are false.

## Possible Strategies
1. **Parse itinerary** for relevant facts (a-f): meeting time, intercity transport, nights, arrival time, first visit, group size.
2. **Evaluate conditions** in order using fact values.
3. **Map first true condition** to hotel option.
4. **Default to Qinglan Hotel** if all conditions are false.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Sequential condition evaluation framework with explicit order (a → f) and fallback to Qinglan Hotel.
- **HT-ht11-abstract-decision-tree**: Hotel selection decision logic with condition mappings (e.g., a → Hechuan, d → Yunbo).
- **HT-ht11-h11**: Arrival time (d) and first visit (e) combination maps to a specific hotel, but exact label requires further data.
- **HT-ht11-h12**: When **a** (meeting before 09:00) and **d** (arrival ≥ 22:00) are both true, **a** takes precedence, but the correct hotel for this combination is ambiguous.
- **HT-ht11-h05**: If **a** is true, select the hotel associated with condition **a** (e.g., Qinglan Hotel), overriding other conditions.

## Execution Checklist
1. **Evaluate condition a**: Meeting starts strictly before 09:00 on the morning after check-in.
   - **True**: Select hotel mapped to condition **a** (e.g., Qinglan Hotel based on HT-ht11-h05).
   - **False**: Proceed to next condition.
2. **Evaluate condition d**: Arrival at or after 22:00 on check-in date.
   - **True**: Select hotel mapped to condition **d** (e.g., Yunbo Hotel based on HT-ht11-h09).
   - **False**: Proceed to next condition.
3. **Evaluate condition b AND c**: Final intercity leg is a train (b = true) AND booking covers ≥3 consecutive nights (c = true).
   - **True**: Select hotel mapped to this combination (e.g., Hechuan Hotel based on HT-ht11-h12).
   - **False**: Default to Qinglan Hotel.

## Cautions
- **Strict order**: Conditions must be evaluated in sequence (a → d → b AND c → default).
- **Time cutoffs**: Arrival time (d) is evaluated against 22:00 on the check-in date, not the following day.
- **Ambiguous mappings**: Condition **a** may map to Qinglan Hotel (HT-ht11-h05) or Hechuan Hotel (HT-ht11-h12), requiring further validation.
- **Default usage**: Qinglan Hotel is only used when all conditions (a, d, b AND c) are false.

Current observations and environment feedback always override this skill.