# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) based on a hierarchical evaluation of service failures, deadlines, and sender role/urgency.

## Possible Strategies
Apply three-tiered condition evaluation:
1. Check for service failure + business impact (P0)
2. Check for no workaround + deadline (P1)
3. Check for executive sender or urgent request (P2)
Default to P3 if all conditions fail

## Retrieved Lessons
- [priority-evaluation-framework] establishes the strict evaluation order: P0 → P1 → P2 → P3
- [MX-mx03-h05] confirms deadline (d) and no workaround (c) together trigger P1
- [MX-mx03-h06] clarifies that when deadline (d) is paired with executive sender (e), P1 is correct
- [MX-mx03-h02] shows explicit urgency (f) with service failure (a) but no deadline (d) results in P1

## Execution Checklist
1. **Check Condition 1 (P0):** Is service failure (a) AND business impact (b) true?
   - In this case: a=true (service failure), b=false (business unaffected) → Condition 1 fails
2. **Check Condition 2 (P1):** Is no workaround (c) AND deadline (d) true?
   - c=true (no workaround), d=true (deadline 09:00 11/10) → Condition 2 applies → Assign P1
3. **Check Condition 3 (P2):** Only if Conditions 1-2 fail, check if sender is executive (e) OR explicit urgency (f)
   - e=true (COO), but Condition 2 already applied → P2 not needed

## Cautions
- Strict evaluation order: Earlier conditions override later ones
- Deadline (d) alone doesn't trigger P1 without no workaround (c)
- Executive sender (e) only triggers P2 if Conditions 1-2 fail
- "Follow usual schedule" explicitly negates urgent request (f)

Current observations and environment feedback always override this skill.