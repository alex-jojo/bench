# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on a structured evaluation of six boolean conditions (a-f) and their priority order.

## Possible Strategies
1. Evaluate conditions in strict priority order: a → b → c → d → e → f
2. For each condition, check if it is true based on trip metadata
3. Apply the corresponding hotel selection rule for the first true condition
4. Use the default hotel if no conditions are true

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order with explicit true/false checks. The default hotel applies only when all conditions are false.
- **HT-ht06-h03**: When a (meeting before 09:00) and e (first visit) are both true, Songting Hotel is selected.
- **HT-ht06-h08**: Avoid Songting Hotel when a is true but other conditions like d or c are false.

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00 on the morning after check-in.  
   - In this case: **true** (08:59)
2. **Check condition b**: Final intercity leg is a train (not coach, flight, or car).  
   - In this case: **false** (intercity coach)
3. **Check condition c**: Booking covers ≥3 consecutive nights.  
   - In this case: **true** (3 nights)
4. **Check condition d**: Arrival ≥22:00 on check-in date.  
   - In this case: **true** (22:00)
5. **Check condition e**: First visit to the city.  
   - In this case: **true**
6. **Check condition f**: ≥2 travelers including lead guest.  
   - In this case: **true** (2 travelers)

**Evaluation Order**:  
- **Condition a** is true (meeting at 08:59) → maps to Songting Hotel (per HT-ht06-h03).  
- **Condition c** and **d** are also true but are evaluated after a.  
- **Condition e** and **f** are true but are evaluated later.  

**Final Decision**: Songting Hotel is selected based on the first true condition (a).

## Cautions
- Conditions must be evaluated in the exact specified order (a → b → c → d → e → f).
- Ensure intercity transport type is correctly classified (coach = false, train = true).
- Default hotel should only be used when all conditions are explicitly false.
- Verify condition mappings against historical feedback to avoid incorrect selections.

Current observations and environment feedback always override this skill.