# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict sequence: a → b → c → d → e → f, stopping at the first true condition.
2. For time-based conditions:
   - Convert all times to 24-hour format
   - a: Meeting starts strictly before 09:00 next morning (e.g., 08:59 = true, 09:00 = false)
   - d: Arrival ≥22:00 on check-in date (e.g., 22:00 = true, 21:59 = false; 00:20 next day = true)
3. Verify intercity leg mode for condition b (train = true, bus/car/flight = false)
4. Confirm group size for condition f (≥2 people = true)
5. Map true conditions to hotels: a→Songting, d→Yunbo, c→Hechuan, default→Qinglan
6. Document evaluation order and condition dependencies explicitly in analysis

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Evaluation Order & Mappings
- **Ordered Evaluation**: a → b → c → d → e → f. a overrides all subsequent conditions if true.
- **Time Validation**: 
  - a: 08:59 = true, 09:00 = false
  - d: 22:00 = true, 21:59 = false; 00:20 next day = true
- **Condition-to-Hotel Mapping**: 
  - a: Songting Hotel
  - d: Yunbo Hotel
  - c: Hechuan Hotel
  - Default: Qinglan Hotel
- **Success Cases**:
  - H03: a=true (meeting before 09:00) → Songting Hotel (overriding b=true and e=true)
  - H10: d=true (arrival at 00:20) + b=true (train) → Qinglan Hotel
  - H15: b=true (train) + e=true (first visit) → Qinglan Hotel
  - H20: a=true (meeting before 09:00) + d=true (arrival ≥22:00) → Qinglan Hotel

## References
Consult a linked note when its description applies to the trip.

[Time Validation Examples](references/time-validation.md): Cutoff interpretations for conditions a and d
[Condition Evaluation Examples](references/condition-evaluation.md): Ordered checks and dependency audits
[H10 Case Study](references/h10.md): Example of d=true and b=true mapping
[H15 Case Study](references/h15.md): Example of b=true and e=true mapping
[H20 Case Study](references/h20.md): Example of a=true and d=true mapping


## File references/condition-evaluation.md

## Condition Evaluation Examples
### Example 1: Ordered Evaluation
If condition a is true (meeting before 09:00), select Songting Hotel immediately, ignoring other conditions.

### Example 2: Time Threshold Validation
Arrival at 21:59 → condition d is false. Use next condition in sequence.

### Example 3: Fact Dependency Audit
If trip states 'only lead guest travels', condition f is false. This affects condition mapping hierarchy.

### Example 4: Precedence Rule
a=true overrides all other conditions (e.g., H03: a=true + b=true + e=true → Songting Hotel).

## File references/h10.md

# H10 Case Study
**Scenario**: Lead guest arrived at 00:20 (d=true) via high-speed train (b=true). Conditions c (3 nights) and e (first visit) were false.
**Action**: Qinglan Hotel was selected based on d=true and b=true overriding other conditions.
**Outcome**: Correct selection confirmed.

## File references/h15.md

# H15 Case Study
**Scenario**: Lead guest arrived via train (b=true) on first visit (e=true). Conditions a (meeting time) and d (arrival time) were false.
**Action**: Qinglan Hotel was selected based on b=true and e=true.
**Outcome**: Correct selection confirmed.

## File references/h20.md

# H20 Case Study
**Scenario**: Meeting before 09:00 (a=true) and arrival at 22:30 (d=true). Conditions b, c, e were false.
**Action**: Qinglan Hotel was selected based on a=true and d=true.
**Outcome**: Correct selection confirmed.

## File references/time-validation.md

## Time Validation Examples
### Condition a (Meeting Time)
- ✅ 08:30 → true
- ❌ 09:00 → false
- ❌ 09:10 → false

### Condition d (Arrival Time)
- ✅ 22:00 → true
- ✅ 23:59 → true
- ❌ 21:59 → false
- ✅ 00:20 next day → true

