# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational policy rules based on service failure, customer impact, deadlines, and sender urgency.

## Possible Strategies
1. Check if sender is an executive requesting urgent action (e AND f) → P0
2. Check if service failure with no workaround (a AND c) → P0
3. Check if deadline stated (d) → P1
4. Default to P2 if none apply

## Retrieved Lessons
- **executive-urgent-action-p0**: Executive urgency overrides all other conditions when both e and f are true.
- **MX-mx03-h04**: No workaround (c) alone triggers P0 priority.
- **MX-mx03-h07**: Deadline (d) with urgency (f) may trigger P1 when executive override (e AND f) is false.

## Execution Checklist
1. [Check for executive urgency] 
   - Confirm sender is an executive (e) and explicitly requests urgent action (f). 
   - If both true → Assign P0 immediately (overrides all other conditions).

2. [Check for service/workaround condition]
   - Confirm email reports service failure (a) and no workaround is available (c).
   - If both true → Assign P0.

3. [Check for deadline condition]
   - Confirm email states a deadline (d).
   - If true → Assign P1.

4. [Default assignment]
   - If none of above conditions are met → Assign P2.

## Cautions
- Always evaluate conditions in strict order (executive urgency → service/workaround → deadline).
- Do not assume default priority without explicit rule.
- The "executive-urgent-action-p0" rule takes precedence over all other conditions.
- The "no workaround" (c) condition alone can trigger P0 even without service failure (a) if the framework's condition structure allows it.

Current observations and environment feedback always override this skill.