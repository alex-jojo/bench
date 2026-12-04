# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct hotel based on the company's travel policy using ordered condition checks.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if arrival after 22:00 via train (HT-ht09-h09)
2. Check if first visit (HT-ht09-h19)
3. Default to other conditions if none apply

## Retrieved Lessons
- HT-ht09-h09: Select Hechuan Hotel when lead guest arrives by train (b=true) and checks in at or after 22:00 (d=true)
- HT-ht09-h19: Select Yunbo Hotel if first visit (e=true) and no earlier conditions apply
- evaluate-conditions-select-hotel: Evaluate conditions in order (a→b→c→d→e→f) and select first matching hotel

## Execution Checklist
1. Verify arrival time: 00:20 on day after check-in (d=true)
2. Confirm transportation mode: High-speed train (b=true)
3. Check first visit status: Guest has visited before (e=false)
4. Check meeting time: 14:00 (a=false)
5. Check number of travelers: Only lead guest (f=false)
6. Apply condition order:
   - If (b AND d) is true → Hechuan Hotel
   - If e is true → Yunbo Hotel
   - If no conditions match → Default hotel

## Cautions
- Must strictly follow condition evaluation order (a→b→c→d→e→f)
- Arrival time comparisons must use local destination time
- Transportation mode classification is critical (train=true, bus/car=false)
- Default hotel only applies when all conditions are false

Current observations and environment feedback always override this skill.