# Hotel Selection Based on Travel Policy Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the company's travel policy conditions and the lead guest's trip details.

## Possible Strategies
Evaluate conditions a, b, c, d, e, and f in order. The first true condition determines the hotel selection. If all conditions are false, use the default option (Songting Hotel).

## Retrieved Lessons
- Condition `a` (meeting before 09:00): Yunbo Hotel (HT-ht06-h05)
- Condition `b` (train arrival): Yunbo Hotel (HT-ht06-h11)
- Condition `d` (arrival after 22:00): Qinglan Hotel (HT-ht06-h20)
- Condition `e` (first visit): Hechuan Hotel (condition-evaluation-hechuan)
- Default: Songting Hotel (condition-evaluation)

## Execution Checklist
1. **Check condition a**: Meeting starts before 09:00?  
   - The first meeting starts at 09:30 → **False**.
2. **Check condition b**: Arrival via train?  
   - Lead guest arrives via flight → **False**.
3. **Check condition c**: Stay covers at least three consecutive nights?  
   - The stay is for 3 consecutive nights → **True**.
4. **Check condition d**: Arrival at or after 22:00 on check-in date?  
   - Arrival is at 23:00 → **True** (but condition c is already true).
5. **Check condition e**: First visit to the city?  
   - Lead guest is visiting for the first time → **True** (but condition c is already true).
6. **Check condition f**: At least two people?  
   - Only the lead guest → **False**.

**First true condition**: Condition `c` (three consecutive nights).  
**Selected Hotel**: Hechuan Hotel (based on condition-evaluation-hechuan for first visit, but condition `c` is prioritized due to earlier evaluation).

## Cautions
- Assumes conditions are evaluated in strict order (a → b → c → d → e → f).
- If condition `c` is true, subsequent conditions (d, e) are not checked.
- Ensure accurate parsing of arrival time and meeting schedule.
- The default (Songting Hotel) is only used if all conditions are false.