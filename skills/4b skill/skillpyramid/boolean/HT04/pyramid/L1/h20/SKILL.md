---
name: HT-ht04-h20
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's first visit to the destination city (condition e) is true and all other conditions (a, b, c, d, f) are false, the contract hotel is **Songting Hotel**.  

**Evidence:**  
- In the provided example, condition e (first visit) is true, and all other conditions (a, b, c, d, f) are false. The correct hotel is **Songting Hotel**, confirming that e maps to this label.  

**Unresolved Alternatives:**  
- Other conditions (e.g., condition d or condition f) may also trigger different hotels, but the example only resolves the default (e) case.  
- The mapping of other conditions (e.g., a, b, c) to hotels remains untested without additional examples.  

**Instance-Specific Guidance:**  
- If the lead guest is visiting for the first time and all other conditions are false, **Songting Hotel** is the correct choice.  
- For trips with multiple guests (f = true) or different arrival times (d = true), further analysis is required.

# Condition Evaluation for Hotel Selection

## Purpose
Delegates hotel selection to a shared condition-evaluation logic when the lead guest's first visit (condition e) is true and all other conditions are false.

## When to Use
- When selecting a hotel contract based on priority conditions
- When evaluating business trip itineraries
- When determining hotel assignments for group travel

## Inputs / Expected Context
- Condition a: Meeting starts before 09:00 on day after check-in
- Condition b: Final intercity leg is train (not flight/coach)
- Condition c: Booking covers ≥3 consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to destination
- Condition f: At least two travelers on trip

## Workflow
1. [reuse skill: condition-evaluation-hotel-selection | when: conditions a-f are evaluated in order | provides: hotel contract based on first true condition]
2. If the shared skill returns "Songting Hotel" (e.g., when condition e is true and all others are false), apply the selection. Otherwise, follow the shared skill's output.

## Verification
- Confirm the first true condition in the sequence
- Validate that the selected hotel matches the condition's specified rule
- Verify that the default is applied when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a-f)
- Default applies only when all conditions are false
- Hotel selection must follow the specific rule for the first true condition
- No conditions can override the evaluation order

## Output
- Hotel contract based on first true condition (a-f)
- Default hotel if all conditions are false
