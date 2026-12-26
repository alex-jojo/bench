# Hotel Policy Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel (Songting, Yunbo, Hechuan, or Qinglan) based on a company's travel policy by evaluating three ordered conditions derived from six predefined facts (a-f).

## Possible Strategies
1. Parse trip details into six facts (a-f) using explicit definitions:
   - a: Meeting starts strictly before 09:00 on the day after check-in
   - b: Final intercity leg is a train (not coach, flight, or car)
   - c: Booking covers at least 3 consecutive nights
   - d: Arrival at or after 22:00 on check-in date
   - e: Lead guest's first visit to the city
   - f: At least two travelers (including lead guest)

2. Evaluate three conditions in strict order, each combining two facts:
   - Condition 1: a AND e (early meeting + first visit)
   - Condition 2: b AND c (train arrival + 3+ nights)
   - Condition 3: d AND f (late arrival + 2+ travelers)

3. Map the first true condition to its corresponding hotel:
   - Condition 1 → Yunbo Hotel (from HT-ht05-h18)
   - Condition 2 → Hechuan Hotel (from HT-ht05-h07)
   - Condition 3 → Qinglan Hotel (from HT-ht05-h20)

4. If all conditions are false, use the default hotel: **Songting Hotel**.

## Retrieved Lessons
- From HT-ht05-h18: When a (early meeting) and e (first visit) are true, select Yunbo Hotel.
- From HT-ht05-h07: When e (first visit) and d (late arrival) are true, select Hechuan Hotel.
- From HT-ht05-h20: When d (late arrival) and f (2+ travelers) are true, select Qinglan Hotel.
- From hotel-selection-hierarchical-evaluation: Conditions must be evaluated in strict order (a > b > c > d > e > f), with the first true condition determining the hotel.

## Execution Checklist
1. **Parse facts from trip details**:
   - a = Meeting starts at 08:59 (true)
   - b = Arriving by intercity coach (false)
   - c = 3 consecutive nights (true)
   - d = Arrival at 21:59 (false)
   - e = Not first visit (false)
   - f = 2 travelers (true)

2. **Evaluate conditions in order**:
   - Condition 1: a AND e → true AND false = false
   - Condition 2: b AND c → false AND true = false
   - Condition 3: d AND f → false AND true = false

3. **Select hotel**:
   - All conditions false → Use default: **Songting Hotel**

## Cautions
- Always evaluate conditions in strict order (a > b > c > d > e > f).
- Ensure fact parsing is precise (e.g., 21:59 is d = false, 22:00+ is d = true).
- Verify that the default hotel (Songting) is used only when all conditions are false.
- Do not assume condition mappings unless explicitly supported by retrieved skills.

Current observations and environment feedback always override this skill.