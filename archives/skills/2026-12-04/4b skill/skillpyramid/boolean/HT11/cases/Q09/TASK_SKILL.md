# Hotel Selection Based on Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the lead guest's trip conditions, leveraging shared condition-priority logic for train-arrival-late-check-in scenarios.

## Possible Strategies
Evaluate conditions a (meeting time), b (train arrival), and c (three-night booking) in order. If any condition is met, apply the corresponding hotel rule. If none apply, use the default.

## Retrieved Lessons
- HT-ht11-h01: Select Hechuan Hotel when condition c (three nights) is true and conditions b/d are false.
- HT-ht11-h07: Select Yunbo Hotel when conditions b (train arrival) and d (late check-in) are both true.
- train-arrival-late-check-in: Delegate to higher-level logic when conditions b and d are both true.

## Execution Checklist
1. **Check condition a (meeting time):**  
   - Meeting starts strictly before 09:00 on the morning after check-in.  
   - In this case, the meeting is at 08:59, so condition a is **true**.  
   - **Action:** Apply condition a's rule (not specified in retrieved skills, so default logic is used).

2. **Check condition b (train arrival):**  
   - Lead guest arrives by train (conventional).  
   - Condition b is **true**.  
   - **Action:** Verify if conditions b and d are both true. Since d is false (arrival at 21:59), this rule does not apply.

3. **Check condition c (three-night booking):**  
   - Booking covers at least three consecutive nights.  
   - Condition c is **true**.  
   - **Action:** Check if conditions b/d are false. Since b is true, this rule does not apply.

4. **Default (condition d):**  
   - Arrival at or after 22:00 on check-in date.  
   - Condition d is **false** (arrival at 21:59).  
   - **Action:** Use default logic if all conditions are false, but since a is true, this is skipped.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d).  
- If condition a is true, the hotel is determined by a's rule (not specified in retrieved skills).  
- Use the default only if all three conditions (a, b, c) are false.  
- Ensure the first true condition takes precedence over subsequent ones.