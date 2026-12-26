# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency based on a structured evaluation of service failures, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline + executive sender (P1)
3. Check for business impact + no workaround (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- From *email-priority-evaluation-framework*: Conditions must be evaluated in strict order (a → b → c → d → e → f), with P0 taking precedence over all other conditions.
- From *MX-mx08-h20*: A deadline and executive sender (d + e) trigger P1 when a, b, c are not all true.
- From *MX-mx08-h18*: Business impact + no workaround (b + c) alone can trigger P1 if higher conditions fail.

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Confirm service failure (a) is true
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If all true → assign **P0**

2. **Check Condition 2 (P1):**
   - Confirm deadline (d) is true
   - Confirm sender is executive (e) is true
   - If both true → assign **P1**

3. **Check Condition 3 (P2):**
   - Confirm business impact (b) is true
   - Confirm no workaround (c) is true
   - If both true → assign **P2**

4. **Default (P3):** 
   - If none of the above conditions apply → assign **P3**

## Cautions
- Strictly follow condition evaluation order (P0 → P1 → P2 → P3)
- A deadline alone (d) without an executive sender (e) does not trigger urgency
- "Follow usual schedule" explicitly negates urgency request (f)
- Executive sender (e) must be combined with other conditions to trigger P1

Current observations and environment feedback always override this skill.