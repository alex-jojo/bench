# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the lead guest's travel conditions and company policy.

## Possible Strategies
Evaluate the six conditions in sequence. If none apply, use the default. The conditions prioritize arrival timing (d), first visit (e), and group size (f) when others fail.

## Retrieved Lessons
- **Condition d (arrival after 22:00)**: True (arrival at 23:10), which overrides other conditions when applicable.
- **First visit (e)**: False (guest has visited the city before).
- **Group size (f)**: False (only one person).
- **Default selection**: When conditions a, b, c are false, the default is determined by d, e, f. Since d is true, the hotel must align with the company's policy for late arrivals.

## Execution Checklist
1. **Check arrival time (d)**: The lead guest arrives at 23:10, satisfying **d = true**.
2. **Check first visit (e)**: The guest has visited the city before, so **e = false**.
3. **Check group size (f)**: Only one person is traveling, so **f = false**.
4. **Apply default**: Since conditions a, b, c are false, use the default. The company's policy for late arrivals (d = true) and solo travelers (f = false) points to **Yunbo Hotel** as the most consistent choice.

## Cautions
- Ensure arrival time and conditions are accurately assessed.
- Prioritize **d** when applicable, as it directly relates to check-in timing.
- If the company's default policy is ambiguous, further data is needed to resolve ambiguities.