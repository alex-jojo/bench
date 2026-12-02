# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the contract hotel based on the company's travel policy by evaluating conditions in order of priority.

## Possible Strategies
1. Evaluate condition a (meeting before 09:00) first. If true, select Hechuan Hotel.
2. If a is false, check conditions b (train arrival) and d (arrival after 22:00). If both are true, select Yunbo Hotel.
3. If b and d are false, check condition c (three consecutive nights). If true, select Hechuan Hotel.
4. If none of the above, use the default (condition d) to select the hotel.

## Retrieved Lessons
- **HT-ht11-h07**: When conditions b (train arrival) and d (arrival after 22:00) are both true, select Yunbo Hotel.
- **train-arrival-late-check-in**: Delegates to higher-level logic when conditions b and d are true.
- **HT-ht11-h11**: Confirms that Yunbo Hotel is selected when both b and d are true.

## Execution Checklist
1. **Check condition a**: Meeting starts strictly before 09:00 on the morning after check-in.  
   - **False** (meeting at 14:00).
2. **Check condition b**: Lead guest arrives by train (high-speed or conventional).  
   - **True** (high-speed train).
3. **Check condition d**: Arrival at or after 22:00 on the check-in date.  
   - **True** (arrival at 00:20 the next day).
4. **Check condition c**: Booking covers at least three consecutive nights.  
   - **False** (trip covers one night).
5. **Apply rule**: Since conditions b and d are both true, select **Yunbo Hotel**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → d → c).
- If the lead guest's arrival method or time changes, re-evaluate conditions.
- The default (condition d) is only used if no other conditions are true.