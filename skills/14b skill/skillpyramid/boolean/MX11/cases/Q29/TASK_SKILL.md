# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical condition evaluation process.

## Possible Strategies
Check conditions in sequence: (1) service failure + business impact + no workaround → P0; (2) deadline + executive OR urgent request → P1; (3) urgent request → P2; default to P3.

## Retrieved Lessons
- The condition hierarchy from "email-priority-evaluation-logic" must be followed strictly
- "MX-mx11-h07" confirms that "follow the usual schedule" explicitly negates urgent request (f = false)
- "MX-mx11-h11" validates that all conditions (a,b,c,d,f) being true would still require checking the hierarchy

## Execution Checklist
1. Check if all of (a = service failure, b = business impact, c = no workaround) are true → assign P0
2. If not, check if (d = deadline AND e = executive) OR (d = deadline AND f = urgent request) → assign P1
3. If not, check if f = urgent request is true → assign P2
4. If none apply, default to P3

## Cautions
- Conditions must be evaluated in strict sequence
- "Follow the usual schedule" explicitly negates urgent request (f = false)
- Executive sender (e) status must be explicitly confirmed
- Deadline (d) alone does not justify higher priority without additional factors

Current observations and environment feedback always override this skill.