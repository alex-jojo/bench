---
name: HT-ht07-h04
description: |
  **Skill Induction for Instance H04 with Default Fallback**
---

**Skill Induction for Instance H04**  
**Observation**: When the lead guest arrives after 22:00 on the check-in date (d = true) and has a meeting before 09:00 the next day (a = true), the correct hotel is not "Songting Hotel."  

**Supporting Trajectory ID**: H04  
**Unresolved Alternatives**:  
- The conditions (a, d, b) being true may map to different hotels, but only "Songting Hotel" was ruled out here.  
- No definitive rule can be established for other conditions (e.g., b or d) without further data.  

**Guidance**:  
If a meeting starts before 09:00 the day after check-in (a = true), prioritize the hotel associated with that condition. Avoid "Songting Hotel" in such cases unless additional facts confirm it. When conditions a, b, and c are all false, use the shared default-hotel-selection fallback.

## Purpose
Determine the correct hotel selection for instance H04, avoiding Songting Hotel under specific conditions and using a shared fallback mechanism when applicable.

## When to Use
Triggered when:
- A meeting starts before 09:00 the day after check-in (a = true), or
- Conditions a, b, and c are all false (shared fallback applies)

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- Check-in date and arrival time (d)
- Meeting schedule (a)
- Hotel selection process context

## Workflow
1. Check if conditions a, b, and c are all false:
   [reuse skill: default-hotel-selection | when: a, b, c all false | provides: fallback to Qinglan Hotel]
2. If not, evaluate if a = true and d = true:
   - If true, avoid "Songting Hotel" unless additional facts confirm it
   - If false, follow unresolved alternatives for other conditions

## Verification
- Confirm that default-hotel-selection is applied when a, b, c are all false
- Validate that Songting Hotel is excluded when a = true and d = true

## Constraints / Guardrails
- Shared fallback only applies when a, b, c are explicitly false
- Songting Hotel exclusion is conditional on a and d being true
- Requires explicit confirmation of meeting times and arrival schedules

## Output
Hotel selection decision for instance H04, either via shared fallback or conditional exclusion of Songting Hotel
