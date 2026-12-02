# Hotel Selection Based on Train Arrival

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the lead guest's travel mode, arrival time, and meeting schedule, adhering to the company's policy.

## Possible Strategies
1. Evaluate conditions a (early meeting), b (train arrival), and d (arrival time) in sequence.
2. Use the first true condition to select the hotel; otherwise, default to the fourth option (Qinglan Hotel).
3. Prioritize condition a if applicable, as it takes precedence over others.

## Retrieved Lessons
- **HT-ht09-h11**: Select Songting Hotel if condition a (early meeting) is true.
- **HT-ht09-h09**: Select Hechuan Hotel if condition b (train arrival) is true.
- **HT-ht09-h17**: Use default logic (Qinglan Hotel) if no conditions apply.

## Execution Checklist
1. **Check condition a**: 
   - Meeting starts strictly before 09:00 on the morning after check-in. 
   - The lead guest's first meeting starts at 08:20, which is before 09:00 → **Condition a is true**.
2. **Apply condition a rule**: 
   - Select **Songting Hotel** as per HT-ht09-h11.
3. **Verify other conditions** (b, d, e, f):
   - **Condition b**: Train arrival → true, but condition a is already true and takes precedence.
   - **Condition d**: Arrival at 23:10 (after 22:00) → true, but condition a is already true.
   - **Condition e**: Not a first visit → false.
   - **Condition f**: Only one person → false.
4. **Default hotel**: Only used if no conditions apply, which is not the case here.

## Cautions
- Ensure arrival time and meeting schedule are correctly interpreted in local time.
- Prioritize condition a if applicable, as it takes precedence over others.
- If the meeting time changes, re-evaluate condition a.
- If the arrival time is before 22:00, condition d is false and does not override condition a.