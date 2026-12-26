# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict sequence: a → b → c → default. Stop at the first true condition.
2. For time thresholds:
   - Condition a: Verify meeting time is strictly before 09:00 (e.g., 08:59 is true, 09:00 is false)
   - Condition d: Confirm arrival is at/after 22:00 on check-in date (e.g., 22:30 is true, 21:59 is false)
3. Check transport type for condition b: Only trains (high-speed or conventional) trigger condition b (ignore local transfers like buses, taxis, or cars).
4. Cross-check all six facts (a-f) against conditions to ensure each is used exactly once.
5. Use the condition-to-hotel mapping in references/condition-mapping.md to select the hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- **Time Thresholds**: Condition a is true for meetings before 09:00 (e.g., 08:59), false at 09:00. Condition d is true for arrivals at/after 22:00 on check-in date (e.g., 00:20 next day).
- **Condition Order**: Evaluate a → b → c → default. Earlier true conditions override later ones.
- **Transport Type**: Only trains (not buses, taxis, or cars) trigger condition b.
- **Fact Mapping**: Systematically verify each of the six facts (a-f) maps correctly to conditions per task rules.
- **Systematic Mapping**: Maintain a reference table linking each condition to its designated hotel to avoid misassociation.

## References
Consult a linked note when its description applies to the trip.

[condition-mapping.md](references/condition-mapping.md): Detailed examples of condition-to-hotel mappings and evaluation order
[classification-evidence.md](references/classification-evidence.md): Transport type classification and temporal cutoff rules


## File references/classification-evidence.md

```markdown
# Transport Type Classification
- **Intercity trains** (high-speed or conventional) trigger condition b.
- **Local transfers** (taxis, buses, cars) do not.

# Temporal Cutoffs
- Condition a: Meeting time must be <09:00 on the morning after check-in.
- Condition d: Arrival time must be ≥22:00 on the check-in date.
```

## File references/condition-mapping.md

```markdown
# Condition-to-Hotel Mapping

## Evaluation Order
1. Condition b (train arrival) → Songting Hotel
2. Condition e (first visit) → Yunbo Hotel
3. Condition c (3+ nights) → Hechuan Hotel
4. Default → Qinglan Hotel

## Time Threshold Examples
- Arrival at 22:00: Condition d is TRUE
- Meeting at 08:59: Condition a is TRUE
- Meeting at 09:00: Condition a is FALSE
```

