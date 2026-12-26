# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of conditions: service failure + business impact → P0; no workaround + deadline → P1; executive sender or urgent request → P2; default to P3.

## Possible Strategies
1. Check for service failure (a) and business impact (b) to trigger P0
2. If not P0, check for no workaround (c) and deadline (d) to trigger P1
3. If not P0/P1, check for executive sender (e) or urgent request (f) to trigger P2
4. Default to P3 if none apply

## Retrieved Lessons
- [priority-evaluation-framework] establishes strict evaluation order: P0 conditions must be checked first, then P1, then P2
- [MX-mx03-h20] confirms service failure (a) takes precedence even if customer is unaffected (b false)
- [MX-mx03-h05] clarifies P1 requires either no workaround (c) or deadline (d), not both
- [MX-mx03-h02] shows urgency (f) alone may not trigger P0 without deadline (d) or executive sender (e)

## Execution Checklist
1. **Check P0 conditions**: 
   - Is service failure (a) reported? 
   - Is customer business affected (b)? 
   - If both true, assign **P0**

2. **Check P1 conditions** (if P0 not met):
   - Is workaround unavailable (c)?
   - Is there a stated deadline (d)?
   - If both true, assign **P1**

3. **Check P2 conditions** (if P0/P1 not met):
   - Is sender an executive (e)?
   - Does email explicitly request urgent action (f)?
   - If either true, assign **P2**

4. **Default to P3** if none of the above conditions are met

## Cautions
- Strictly follow evaluation order: P0 → P1 → P2 → P3
- A deadline (d) alone does not trigger P1 without no workaround (c)
- Executive sender (e) or urgency request (f) only triggers P2 if P0/P1 conditions are false
- Urgent request (f) does not override P0/P1 conditions even if explicitly stated
- Always verify facts from email content, not assumptions

Current observations and environment feedback always override this skill.