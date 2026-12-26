# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection under corporate travel policy based on six boolean conditions (a-f) evaluated in sequence.

## Possible Strategies
1. Parse trip details into boolean conditions a-f
2. Evaluate three ordered conditions using facts
3. Select hotel based on first true condition or default

## Retrieved Lessons
- **hotel-selection-protocol**: Evaluates conditions in sequence (a → f), with the first true condition determining the hotel choice.
- **HT-abstract-hotel-selection**: Confirms the need for strict condition evaluation order and explicit default mapping.
- **HT-ht01-h10**: Demonstrates that when b (intercity train) and d (arrival ≥22:00) are true, the correct hotel is Hechuan Hotel.

## Execution Checklist
1. **Parse trip details**:
   - Check if meeting starts before 09:00 (a = true)
   - Determine if final intercity leg is a train (b = true)
   - Verify if stay includes ≥3 consecutive nights (c = false)
   - Compare arrival time with 22:00 (d = true)
   - Confirm if first visit to city (e = false)
   - Ensure ≥2 travelers (f = true)

2. **Evaluate conditions in order**:
   - **Condition 1**: a AND e → false (a = true, e = false)
   - **Condition 2**: b AND d → true (both true)
   - **Condition 3**: c AND f → false (c = false)

3. **Select hotel**:
   - First true condition is **b AND d**, which maps to **Hechuan Hotel** (as per HT-ht01-h10)

## Cautions
- Conditions must be evaluated in strict order (a → f)
- Each fact is used exactly once across conditions
- Default hotel is used only if all conditions are false
- Hotel-to-condition mappings require explicit definitions (not all provided in this skill)

Current observations and environment feedback always override this skill.