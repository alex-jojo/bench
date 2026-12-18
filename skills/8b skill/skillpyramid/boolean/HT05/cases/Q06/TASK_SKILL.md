# Hotel Selection Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on the company's travel policy by evaluating conditions a, b, c, d, e, and f in sequence, using the first true condition's mapping or the default option.

## Possible Strategies
1. **Check Meeting Time (a):** If the meeting starts strictly before 09:00 on the day after check-in, select Hechuan Hotel.
2. **Assess Intercity Transport (b):** If the lead guest arrives via train, evaluate arrival time (d) to select Yunbo Hotel.
3. **Verify Stay Duration (c):** If the booking covers at least three consecutive nights, apply the corresponding hotel mapping.
4. **Check Arrival Time (d):** If arrival is at or after 22:00 on the check-in date, select Yunbo Hotel.
5. **First Visit (e):** If the lead guest is visiting for the first time, apply the mapped hotel for this condition.
6. **Group Size (f):** If at least two people are on the trip, use the default hotel option.

## Retrieved Lessons
- **Condition a (Meeting before 09:00):** Select Hechuan Hotel if true (ht-ht05-h11) or Qinglan Hotel if true (ht-ht05-h02).
- **Condition b (Train arrival):** Select Yunbo Hotel if true (ht-ht05-h07, HT-ht05-h16).
- **Condition d (Arrival after 22:00):** Select Yunbo Hotel if true (ht-ht05-h07).
- **Default Fallback:** Use the default hotel (e.g., Qinglan Hotel) if all conditions a–f are false (condition-evaluation-process).

## Execution Checklist
1. **Evaluate condition a:** Check if the meeting starts before 09:00. In this case, the meeting is at 14:00 (false).
2. **Evaluate condition b:** Confirm the lead guest’s intercity leg. The route is a flight (false).
3. **Evaluate condition c:** Verify stay duration. The trip covers one night (false).
4. **Evaluate condition d:** Compare arrival time (20:40) with 22:00. Arrival is before cutoff (false).
5. **Evaluate condition e:** Check if this is the lead guest’s first visit. Yes (true).
6. **Evaluate condition f:** Confirm group size. Three travelers (true).
7. **Apply default if all conditions a–f are false:** Since e and f are true, this step is skipped.

## Cautions
- **Condition Priority:** Conditions are evaluated in strict order (a → b → c → d → e → f). Ensure no higher-priority condition overrides lower ones.
- **Default Mapping:** The default hotel (e.g., Qinglan Hotel) is only used if all conditions are false. Explicitly verify this scenario.
- **Ambiguity in e:** No direct mapping for condition e in retrieved skills. Rely on the default if e is true and no other condition applies.

Current observations and environment feedback always override this skill.