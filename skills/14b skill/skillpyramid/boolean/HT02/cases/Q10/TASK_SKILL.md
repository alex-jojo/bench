# Hotel Policy Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip by evaluating ordered conditions (a-f) and mapping the first true condition to a hotel option.

## Possible Strategies
Evaluate conditions in sequence (a → b → c → d → e → f), selecting the first true condition's mapped hotel. If all conditions are false, apply the default rule.

## Retrieved Lessons
- **hotel-selection-condition-evaluation**: Conditions are evaluated in strict order, with the first true condition dictating the hotel choice. The default is used only if no conditions apply.
- **HT-ht02-h05**: When condition **a** (early morning meeting) is true, the correct hotel is **Qinglan Hotel**.
- **HT-ht02-h04**: Confirms **Qinglan Hotel** is incorrect when **a** is true in some cases, but **HT-ht02-h05** provides a confirmed correct mapping for **a → Qinglan**.

## Execution Checklist
1. **Parse trip details**:
   - Check meeting time: Is it strictly before 09:00 on the day after check-in? (Condition **a**)
   - Check arrival time: Is it ≥22:00 on the check-in date? (Condition **d**)
   - Check if lead guest has visited before: (Condition **e**)
   - Check final intercity leg: Is it a train? (Condition **b**)
   - Check number of travelers: ≥2 people? (Condition **f**)

2. **Evaluate conditions in order**:
   - If **a** is true (e.g., meeting at 08:45), select **Qinglan Hotel**.
   - If **a** is false, check **b** (train arrival). If true, select the mapped hotel.
   - Continue sequentially through **c**, **d**, **e**, **f**.

3. **Apply default rule** if all conditions are false.

## Cautions
- Condition-to-hotel mappings are not explicitly defined in the task; rely on historical feedback (e.g., **HT-ht02-h05** confirms **a → Qinglan**).
- **HT-ht02-h04** indicates **Qinglan** may be incorrect for **a** in some cases, but **HT-ht02-h05** provides a confirmed correct mapping.
- Ensure the correct condition order is used (a → b → c → d → e → f).

Current observations and environment feedback always override this skill.