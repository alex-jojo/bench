# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate sequential conditions (arrival time, transportation mode, and stay duration) to determine the appropriate contract hotel for a business trip, using the first true condition's mapping or default to Qinglan Hotel.

## Possible Strategies
1. Parse the itinerary for key details: arrival time, guest history, transportation mode, stay duration, and group size.
2. Evaluate conditions in the predefined order: 
   - Condition 1: Check if arrival time meets the 22:00 cutoff (d).
   - Condition 2: Check if the lead guest arrived by train and is not a first-time visitor (b AND NOT e).
   - Condition 3: Check if the stay is at least three nights and includes multiple travelers (c AND f).
3. Select the hotel mapped to the first true condition or use Qinglan Hotel as the fallback.

## Retrieved Lessons
- **hotel-selection-abstract-framework**: Conditions must be evaluated in strict order, with the first true condition determining the hotel selection. Lower-level skills define specific condition-hotel mappings (e.g., d → Yunbo Hotel).
- **HT-ht11-abstract-decision-tree**: The default hotel (Qinglan) is used only when all conditions are explicitly false. Condition mappings (e.g., d → Yunbo, b AND NOT e → Hechuan) must be validated against historical data.
- **HT-ht11-h09**: When both arrival after 22:00 (d) and a meeting before 09:00 (a) are true, Yunbo Hotel is selected. However, if only d is true, the mapping may still apply.

## Execution Checklist
1. **Parse itinerary details**:
   - Check-in date and arrival time (e.g., 00:20 on the day after check-in).
   - Lead guest's visit status (e.g., "has visited before" → e = false).
   - Transportation method (e.g., high-speed train → b = true).
   - Stay duration (e.g., one night → c = false).
   - Group size (e.g., only the lead guest → f = false).

2. **Evaluate conditions in order**:
   - **Condition 1 (d)**: Is arrival at or after 22:00 on the check-in date? 
     - In this case: Arrival at 00:20 the next day → **d = true**.
   - **Condition 2 (b AND NOT e)**: Is the final intercity leg a train (b = true) and is this not the lead guest's first visit (e = false)?
     - In this case: b = true, e = false → **Condition 2 = true**.
   - **Condition 3 (c AND f)**: Is the stay at least three nights (c = false) and are there at least two travelers (f = false)?
     - In this case: c = false, f = false → **Condition 3 = false**.

3. **Select the first true condition's mapped hotel**:
   - **Condition 1 (d)** is true → Map to **Yunbo Hotel** (based on HT-ht11-h09 and HT-ht11-h05, where d is associated with Yunbo Hotel when a is false).

4. **Fallback to Qinglan Hotel** only if all conditions are false.

## Cautions
- **Strict condition order**: Conditions must be evaluated in sequence (1 → 2 → 3). Earlier conditions override later ones.
- **Transportation classification**: Only trains (including high-speed) qualify for condition 2 (b = true). Local transfers (e.g., metro) do not count.
- **Ambiguous mappings**: Some condition-hotel mappings (e.g., d → Yunbo vs. d → Hechuan) require further validation from historical data.
- **Default fallback**: Qinglan Hotel is used only when all conditions (1, 2, 3) are explicitly false.

Current observations and environment feedback always override this skill.