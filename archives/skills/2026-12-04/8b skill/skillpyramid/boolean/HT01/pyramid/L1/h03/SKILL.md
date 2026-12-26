---
name: HT-ht01-h03
description: |
  Hotel selection for train arrival condition using shared priority framework
---

# Hotel Selection for Train Arrival Condition

## Purpose
Selects hotel based on condition b (train arrival) when other conditions are false, using the shared condition evaluation framework.

## When to Use
- When lead guest arrives via train (b = true)
- When conditions a, c, d are false
- When evaluating hotel options after condition priority check

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Intercity transportation type (b)
- Meeting schedule (a)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: condition priority check | provides: ordered condition evaluation]
2. If condition b is true:  
   - Select **Yunbo Hotel** (confirmed for train arrival scenarios)  
3. If condition b is false but condition c is true:  
   - Use default hotel (**Qinglan Hotel**)  
4. If all conditions false:  
   - Use default hotel (**Qinglan Hotel**)  

## Verification
- Confirm **Yunbo Hotel** selection when b = true and other conditions are false  
- Validate default selection when all conditions fail  
- Ensure condition priority order is maintained through shared framework  

## Constraints / Guardrails
- Must follow shared condition priority (a > b > c > d)  
- Cannot override condition mappings in dependent skills  
- Requires complete evaluation through shared framework first  
- Preserves specific hotel mappings for condition b  

## Output
- **Yunbo Hotel** when b = true and other conditions are false  
- Default hotel (**Qinglan Hotel**) otherwise
