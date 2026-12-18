# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions sequentially**: Check **a** (meeting before 09:00), then **b** (train arrival), then **c** (≥3 nights). Use first true condition's mapped hotel.
2. **Strict order enforcement**: Confirm ≥2 people (**f**) first. Validate all six facts (a-f) exactly once across conditions.
3. **Condition-to-hotel mapping**: **a**=Qinglan, **b**=Yunbo, **c**=Hechuan; default=Songting.
4. **Arrival time check**: For **d**, arrival ≥22:00 on check-in date or ≥00:20 next day triggers true.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Critical Condition Checks
1. **Evaluation order**: Always process **a → b → c**. Prioritize earlier conditions to avoid overriding valid criteria.
2. **Intercity leg**: Train (high-speed/conventional) = **b**=true; flight/bus/car = **b**=false.
3. **Trip size**: Verify ≥2 people (**f**) before evaluating other conditions.
4. **Arrival time**: For **d**, arrival ≥22:00 on check-in date or ≥00:20 next day.
5. **Success memories**: H14 resolved ambiguity by prioritizing **e** (first visit); H18 used **b** (train arrival); H19 confirmed **a** (meeting time) as critical.
6. **Mapping**: **a**=Qinglan, **b**=Yunbo, **c**=Hechuan; default=Songting.

## References
Consult a linked note when its description applies to the trip.

- [Condition Evaluation Guide](references/condition-evaluation.md): Prioritization logic and intercity leg classification.
- [Condition Mapping](references/condition-mapping.md): Systematic correspondence between conditions and hotels.


## File references/condition-evaluation.md

## Condition Evaluation Workflow
1. **Order**: Always check **a** → **b** → **c**. The first true condition dictates the choice.
2. **Train Arrival**: If lead guest arrives by train (high-speed or conventional), set **b**=true. Ignore local transfers.
3. **Intercity Leg**: Flight, bus, or car = **b**=false. Only trains trigger **b**=true.
4. **Three Nights**: **c**=true only if prior conditions fail and booking spans ≥3 consecutive nights.

## File references/condition-mapping.md

## Condition-to-Hotel Mapping
- Condition a (meeting before 09:00) → Qinglan Hotel
- Condition b (train arrival) → Yunbo Hotel
- Condition c (3+ nights) → Hechuan Hotel
- Condition d (arrival ≥22:00) → Songting Hotel
- Condition e (first visit) → Qinglan Hotel
- Condition f (≥2 people) → Yunbo Hotel

