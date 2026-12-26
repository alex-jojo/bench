# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured condition evaluation sequence.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) all apply → assign P0
2. If not, check if (deadline (d) AND executive sender (e)) OR (deadline (d) AND urgent request (f)) → assign P1
3. If not, check if urgent request (f) alone is present → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From **MX-mx11-h06**: Confirm that a + b + c = P0, even if deadline (d) is present
- From **MX-mx11-h11**: Verify that executive sender (e) and deadline (d) combination triggers P1
- From **MX-mx11-h03**: Ensure urgent request (f) alone triggers P2 only when conditions 1 and 2 are false

## Execution Checklist
1. Confirm service status: Is the service failing (a)? [Current: No]
2. Check business impact: Is customer work blocked (b)? [Current: Yes]
3. Verify workaround availability: Is no workaround available (c)? [Current: Yes]
4. If a, b, c all true → Assign P0
5. If not, check deadline (d) and sender role: Is d true AND e true? [Current: Yes (d=true, e=true)]
6. If step 5 true → Assign P1
7. If not, check if f is true (urgent request) → Assign P2
8. If none apply → Default to P3

## Cautions
- Conditions must be evaluated in strict sequence
- Do not assume missing facts (e.g., a is explicitly false here)
- Executive sender (e) status only affects condition 2
- Deadline (d) alone does not justify higher priority without additional factors

Current observations and environment feedback always override this skill.