# Evaluate Trip Conditions and Select Hotel

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on business trip conditions (a-f) evaluated in order, using predefined mappings from retrieved skills.

## Possible Strategies
1. Evaluate conditions in the strict order a → b → c → d → e → f
2. Apply the first true condition's hotel mapping from retrieved skills
3. Default to Qinglan Hotel if no conditions match

## Retrieved Lessons
- HT-ht09-h07: Select Yunbo Hotel when condition a (early meeting) is true and no higher-priority conditions apply
- HT-ht09-h08: Select Hechuan Hotel for 3-night group bookings (conditions c and f true)
- HT-ht09-h19: Select Yunbo Hotel when condition e (first visit) is true and earlier conditions are false

## Execution Checklist
1. Check condition a: Meeting starts before 09:00 on day after check-in
   - True: Select Yunbo Hotel (HT-ht09-h07)
2. If a is false, check condition b: Lead guest arrives by train
   - True: Continue evaluation
3. Check condition c: Booking covers 3+ consecutive nights
   - True with 2+ travelers (f): Select Hechuan Hotel (HT-ht09-h08)
4. Check condition d: Arrival at or after 22:00 on check-in date
   - True: Continue evaluation
5. Check condition e: Lead guest's first visit to city
   - True: Select Yunbo Hotel (HT-ht09-h19)
6. If all conditions false: Default to Qinglan Hotel

## Cautions
- Arrival time cutoff (22:00) strictly defines condition d
- Intercity coach arrival makes condition b false
- First visit status (e) is false in this case
- Always follow the strict evaluation order a → b → c → d → e → f

Current observations and environment feedback always override this skill.