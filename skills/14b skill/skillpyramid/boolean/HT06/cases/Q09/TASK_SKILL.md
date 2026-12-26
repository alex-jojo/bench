# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate trip metadata against ordered conditions (a-f) to select a contract hotel from four options, prioritizing the first true condition.

## Possible Strategies
1. Parse trip metadata for key facts (arrival time, meeting time, travel method, etc.)
2. Map facts to conditions a-f using strict definitions
3. Evaluate conditions in order a → b → c → d → e → f
4. Apply the hotel associated with the first true condition
5. Use default hotel if no conditions are true

## Retrieved Lessons
- **ordered-condition-hotel-selection**: Conditions must be evaluated in strict priority order (a-f) with explicit true/false checks.
- **HT-ht06-h03**: When a (early meeting) and e (first visit) are both true, Songting Hotel is selected.
- **HT-ht06-h08**: Avoid Songting Hotel when a is true but other conditions (like d or c) are false.
- **HT-ht06-h01**: Default hotel applies when no higher-priority condition overrides it.

## Execution Checklist
1. **Check condition a**: Is the meeting strictly before 09:00 on the morning after check-in?
   - Yes (08:59) → Songting Hotel (based on HT-ht06-h03: a AND e = true)
2. **If a is false**, check condition b: Is the final intercity leg a train?
   - No (intercity coach) → Skip to next condition
3. **If b is false**, check condition c: ≥3 consecutive nights?
   - Yes → This would normally map to a hotel, but since a is already true, this is irrelevant
4. **If c is false**, check condition d: Arrival ≥22:00 on check-in date?
   - No (21:59) → Skip
5. **If d is false**, check condition e: First visit to city?
   - Yes → Combined with a = true, this reinforces Songting Hotel (HT-ht06-h03)
6. **If e is false**, check condition f: ≥2 travelers?
   - Yes → Irrelevant since a is already true

## Cautions
- Strictly follow the ordered condition sequence (a → b → c → d → e → f)
- Arrival time comparisons must use local time
- Default hotel is only used when all conditions are false
- Avoid assuming hotel mappings not explicitly confirmed by retrieved skills
- HT-ht06-h08 suggests Songting Hotel might be incorrect in some a = true scenarios, but HT-ht06-h03 explicitly links a AND e to Songting

Current observations and environment feedback always override this skill.