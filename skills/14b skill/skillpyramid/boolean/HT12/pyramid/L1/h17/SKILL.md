---
name: HT-ht12-h17
description: |
  **Skill for Instance H17** with shared condition evaluation
---

# Skill for Instance H17

## Purpose
Determine the correct hotel for business trips where a meeting occurs before 09:00 on the day after check-in (a = true), arrival is after 22:00 on check-in date (d = true), and the lead guest is not visiting the city for the first time (e = false). Uses shared condition evaluation logic.

## When to Use
When evaluating a business trip itinerary where:
- Meeting starts before 09:00 on the day after check-in (a = true)
- Hotel arrival is at or after 22:00 on check-in date (d = true)
- Lead guest is not visiting the city for the first time (e = false)

## Inputs / Expected Context
- Business trip itinerary with observations about:
  - Meeting time after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. Check if a = true (meeting before 09:00 on day after check-in)
2. Check if d = true (arrival at or after 22:00 on check-in date)
3. Check if e = false (not first visit to destination)
4. If all three are true, delegate to shared evaluation process:
   [reuse skill: ht-evaluate-conditions-in-order | when: a,d,e conditions met | provides: hotel selection based on full condition sequence]

## Verification
- Confirm that the shared evaluation process is used only when a, d, and e conditions are explicitly true.
- Validate that the shared skill's default (Qinglan Hotel) is used only when all conditions are false.
- Ensure the original rule (Songting Hotel is ruled out in this scenario) is preserved through the shared evaluation logic.

## Constraints / Guardrails
- Only use the shared evaluation process when a, d, and e are explicitly true.
- Do not assume any specific hotel mapping beyond the shared process.
- The original rule about Songting Hotel being ruled out in this scenario must be reflected in the shared skill's condition-hotel mapping.

## Output
The selected hotel name (Songting, Yunbo, Hechuan, or Qinglan) based on the shared evaluation process, with special handling for the a,d,e condition combination.
