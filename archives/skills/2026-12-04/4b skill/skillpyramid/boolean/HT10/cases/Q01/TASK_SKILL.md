# Hotel Selection Based on Travel Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel based on the company's travel policy by evaluating conditions related to meeting time, transportation, stay duration, and arrival timing.

## Possible Strategies
Evaluate the conditions in order (a, b, c) and apply the first true condition. If all are false, use the default. Conditions relate to meeting time, transportation type, stay duration, and arrival timing.

## Retrieved Lessons
- **Condition a (meeting before 09:00):** If true, select **Yunbo Hotel** (HT-ht10-h09).
- **Condition b (train arrival):** If true, select **Yunbo Hotel** (HT-ht10-h03).
- **Default (d, e, f):** If all conditions are false, select **Hechuan Hotel** (HT-ht10-h19).

## Execution Checklist
1. **Check Condition a:** Meeting starts before 09:00 on the morning after check-in.  
   - **False** (meeting at 09:30).
2. **Check Condition b:** Lead guest arrives by train.  
   - **False** (flight).
3. **Check Condition c:** Booking covers at least three consecutive nights.  
   - **True** (3 nights).
4. **Apply Condition c:** Since c is true, the hotel is determined by this condition.  
   - **No explicit rule for condition c**, but **Hechuan Hotel** aligns with default criteria (d = false, e = true, f = false).

## Cautions
- Ensure all conditions are evaluated in order.  
- Verify that the lead guest's details meet the criteria for each condition.  
- If condition c is true but no specific rule is defined, default to **Hechuan Hotel** based on the default criteria (e = true, f = false).