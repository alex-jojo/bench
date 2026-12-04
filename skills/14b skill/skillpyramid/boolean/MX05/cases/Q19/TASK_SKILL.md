# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using organizational rules based on service status, business impact, and urgency indicators.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a), business impact (b), and workaround availability (¬c) trigger P0
2. Check if no workaround (c) or deadline (d) trigger P1
3. Check if executive sender (e) or urgent request (f) trigger P2
4. Default to P3 if none apply

## Retrieved Lessons
- When a, b, and ¬c are all true, assign P0 immediately (Service-Failure-Business-Impact-No-Workaround-P0)
- Use hierarchical condition checks: (a ∧ b ∧ ¬c) → P0, (c ∨ d) → P1, (e ∨ f) → P2, else P3 (email-priority-evaluation-framework)
- Conditions must be evaluated in strict order with no lower-level skills overriding the hierarchy (priority-evaluation-ordered-conditions)

## Execution Checklist
1. Verify service failure status (a): 
   - Check if email reports internal processing service failure
2. Confirm business impact (b):
   - Check if customer work is affected
3. Check workaround availability (c):
   - Verify if workaround exists for the request
4. Evaluate deadline status (d):
   - Check if email states a completion deadline
5. Confirm sender role (e):
   - Check if sender is an executive
6. Check urgency request (f):
   - Verify if sender explicitly asks for urgent/immediate action
7. Apply condition hierarchy:
   - If a, b true and c false → P0
   - Else if c or d true → P1
   - Else if e or f true → P2
   - Else → P3

## Cautions
- Requires explicit confirmation of all factual conditions from email content
- Ambiguous deadline statements may require clarification
- Do not assume urgency (e/f) overrides conditions unless higher-priority conditions are not met
- Executive sender (e) alone does not guarantee P2 unless paired with urgent request (f) or other conditions

Current observations and environment feedback always override this skill.