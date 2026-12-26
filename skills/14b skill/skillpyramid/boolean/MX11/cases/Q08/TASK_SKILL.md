# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Check conditions in sequence: 
1. Service failure + business impact + no workaround → P0
2. Deadline + executive OR urgent request → P1
3. Urgent request → P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic** provides the condition hierarchy: (a AND b AND c) → P0; (d AND (e OR f)) → P1; f → P2; else P3
- **MX-mx11-h06** confirms that a + b + c combination overrides deadlines and sender status for P0
- **MX-mx11-h07** emphasizes that "follow the usual schedule" explicitly negates urgent request (f = false)

## Execution Checklist
1. **Check condition 1**: 
   - Is service failure (a) true? 
   - Is business impact (b) true?
   - Is no workaround (c) true?
   - If all true → assign P0

2. **Check condition 2**:
   - Is deadline (d) stated?
   - Is sender an executive (e)?
   - Is urgent action requested (f)?
   - If (d AND (e OR f)) → assign P1

3. **Check condition 3**:
   - If f is true (explicit urgent request) → assign P2

4. **Default**:
   - If none apply → assign P3

## Cautions
- Requires precise parsing of email content for all six facts (a-f)
- Executive role detection may need title parsing (e.g., "Project Specialist" ≠ executive)
- Deadline detection must handle relative time references (e.g., "next day" vs "imminent")
- "Follow the usual schedule" explicitly negates urgent request (f = false) even with deadlines

Current observations and environment feedback always override this skill.