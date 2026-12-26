# Hotel Selection Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the contract hotel based on the company's travel policy by evaluating conditions a → c → d → e → f in priority order, with specific mappings for train arrivals and first visits.

## Possible Strategies
1. **Check condition `a`**: If the first meeting after check-in starts strictly before 09:00 (false in this case), select the mapped hotel.
2. **Check condition `c`**: If the booking covers at least three consecutive nights (true for 5 nights), select the mapped hotel.
3. **Check condition `d`**: If arrival is at or after 22:00 on check-in date (false for 21:15), select the mapped hotel.
4. **Check condition `e`**: If this is the lead guest's first visit (true), select Songting Hotel (HT-ht03-h10).
5. **Check condition `f`**: If at least two people are on the trip (false for solo travel), select the mapped hotel.
6. **Default**: If all conditions are false, select Qinglan Hotel.

## Retrieved Lessons
- **HT-ht03-h10**: When `e = true` (first visit) and `b = true` (train arrival), select **Songting Hotel**.
- **condition-b-yunbo-hotel**: If `b = true` (train arrival), prioritize **Yunbo Hotel** unless overridden by higher-priority conditions.
- **condition-evaluation-workflow**: Conditions are evaluated in strict priority order: `a → c → d → e → f`.

## Execution Checklist
1. **Identify true conditions in order**:  
   - `a` (meeting before 09:00): **False** (meeting at 09:10).  
   - `c` (3+ consecutive nights): **True** (5 nights).  
   - `d` (arrival ≥22:00): **False** (arrival at 21:15).  
   - `e` (first visit): **True**.  
   - `f` (≥2 people): **False** (solo travel).  

2. **Map conditions to hotels**:  
   - `c` (3+ nights) → **Qinglan Hotel** (default per condition-evaluation-workflow).  
   - `e` (first visit + train arrival) → **Songting Hotel** (HT-ht03-h10).  

3. **Resolve conflicts**:  
   - `e` has higher priority than `c` due to HT-ht03-h10.  
   - Final selection: **Songting Hotel** (e = true + b = true).

## Cautions
- **Condition priority**: Always evaluate `a → c → d → e → f` in order.  
- **Train arrival**: `b = true` (train) triggers Yunbo Hotel, but HT-ht03-h10 overrides it for first visits.  
- **Solo travel**: `f = false` excludes hotels tied to group policies.  
- **Arrival time**: `d = false` (21:15) excludes hotels requiring late-night arrivals.  

Current observations and environment feedback always override this skill.