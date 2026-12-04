---
name: HT-ht07-h08
description: |
  Select Songting Hotel for early morning meetings, with fallback to Qinglan Hotel via default-hotel-selection when conditions a, b, c are all false.
---

# Hotel Selection for Early Morning Meetings

## Purpose
Determine the correct hotel for a business trip based on the timing of the first meeting after check-in, with fallback to Qinglan Hotel via default-hotel-selection when no other conditions apply.

## When to Use
Triggered when the first meeting on the day after check-in starts strictly before 09:00 local time (condition `a` true), or when conditions `a`, `b`, and `c` are all false.

## Inputs / Expected Context
- Scheduled check-in date and time
- Time of the first meeting on the day after check-in
- Evaluation status of conditions `a`, `b`, and `c`
- Hotel selection process has reached the fallback stage

## Workflow
1. Check if condition `a` is true (meeting starts before 09:00 on the morning after check-in). If true, select **Songting Hotel**.
2. If condition `a` is false, confirm whether conditions `b` or `c` are true. If either is true, apply their respective hotel selection rules (not detailed in this skill).
3. If conditions `a`, `b`, and `c` are all false, [reuse skill: default-hotel-selection | when: all three conditions false | provides: Qinglan Hotel fallback].

## Verification
- For condition `a`: Confirm the meeting time is strictly before 09:00 on the morning after check-in.
- For fallback: Verify that all three conditions (`a`, `b`, `c`) are explicitly false before applying the default rule.

## Constraints / Guardrails
- Only applies to the first meeting on the day after check-in.
- Does not override conditions `d`, `e`, or `f` if they are true.
- Requires explicit confirmation that no other conditions have been met before using the fallback.

## Output
- **Songting Hotel** if condition `a` is true.
- **Qinglan Hotel** if conditions `a`, `b`, and `c` are all false.
