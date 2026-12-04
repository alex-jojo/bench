# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options (Songting, Yunbo, Hechuan, Qinglan) by evaluating conditions a-f in priority order and applying predefined mappings or defaults.

## Possible Strategies
1. Parse trip details to extract condition truth values (arrival time, guest history, travel method, party size, meeting time).
2. Evaluate conditions in strict priority order: a → b → c → d → e → f.
3. Select the first true condition's mapped hotel or default if all are false.
4. Apply domain-specific exclusions (e.g., Qinglan Hotel exclusion when d and e are both true).

## Retrieved Lessons
- **HT-ht12-h14**: Excludes Qinglan Hotel when d (late arrival) and e (first visit) are both true.
- **standardized-condition-evaluation**: Evaluates conditions a-f in strict priority order and stops at the first true condition.
- **HT-ht12-h08**: Maps conditions to hotels (e.g., a → Songting, d → Yunbo, e → Qinglan) and uses Hechuan as the default.

## Execution Checklist
1. **Parse Trip Details**:
   - Arrival time: 20:40 on check-in date → d = false (before 22:00).
   - Lead guest has visited before → e = false.
   - Travel method: Flight + metro → b = false (flight is not train).
   - Party size: 3 travelers → f = true.
   - Meeting time: 14:00 → a = false (after 09:00).
   - Booking duration: 1 night → c = false.

2. **Evaluate Conditions in Priority Order**:
   - a = false (meeting after 09:00).
   - b = false (flight, not train).
   - c = false (1 night < 3 nights).
   - d = false (arrival at 20:40 < 22:00).
   - e = false (not first visit).
   - f = true (3 travelers).

3. **Select Hotel**:
   - The first true condition is **f** (party size ≥ 2).
   - Predefined mappings (from HT-ht12-h08) suggest **Hechuan Hotel** is the default when no higher-priority conditions are true.
   - No explicit mapping for f is provided, but **Hechuan Hotel** is the fallback in similar scenarios.

4. **Apply Exclusions**:
   - d = false and e = false → Qinglan Hotel exclusion rule (HT-ht12-h14) does not apply.

## Cautions
- Condition-to-hotel mappings are instance-specific and not explicitly provided in this task context.
- Default hotel selection (Hechuan) assumes no higher-priority conditions are true.
- Travel method (flight) explicitly affects condition b (b = false).
- Ensure the first true condition is evaluated correctly, even if mappings are inferred from similar examples.

Current observations and environment feedback always override this skill.