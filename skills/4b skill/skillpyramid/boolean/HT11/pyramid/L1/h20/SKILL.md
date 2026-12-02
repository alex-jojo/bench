---
name: HT-ht11-h20
description: |
  **Skill:** When the lead guest arrives by train (condition b is true), delegate hotel selection to the prioritized condition evaluation system.
---

# Train Arrival Hotel Selection

## Purpose  
Determine the contract hotel when the lead guest arrives by train, using the prioritized condition evaluation system.

## When to Use  
- Condition b (train arrival) is true  
- The prioritized condition evaluation system (hotel-selection-based-on-condition-priority) is used to determine the hotel.

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Check if condition b is true.  
2. [reuse skill: hotel-selection-based-on-condition-priority | when: condition b is true | provides: hotel selection based on priority order (a→b→c→d)]  
3. The prioritized system evaluates conditions in order and delegates to appropriate rules (e.g., train-arrival-late-check-in for b/d true cases).

## Verification  
- Confirm condition b is true.  
- Ensure the reuse reference to the prioritized system is correctly applied.  
- Validate that the selected hotel aligns with the hidden logic (Hechuan Hotel for b-only, Yunbo Hotel for b/d true).

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  
- The prioritized system must be available for reuse.  

## Output  
Hotel selected based on the prioritized condition evaluation system. Specialized rules (e.g., train-arrival-late-check-in) override when applicable.
