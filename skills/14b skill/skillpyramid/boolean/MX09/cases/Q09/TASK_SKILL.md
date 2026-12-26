# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## Possible Strategies
Evaluate conditions in this strict sequence:
1. Check if sender is an executive (e) → assign P0
2. Check if service failure (a) AND business impact (b) AND no workaround (c) → assign P0
3. Check if business impact (b) AND deadline (d) → assign P1
4. Check if deadline (d) OR urgent request (f) → assign P2
5. Default to P3 if none of the above apply

## Retrieved Lessons
- From **email-priority-assignment-hierarchical-evaluation**: Conditions must be evaluated in exact order (e → a+b+c → b+d → d/f). Executive sender (e) triggers P0 regardless of other factors.
- From **MX-mx09-h20**: When a, b, and c are true, P0 is required even with a deadline (d). Sender instructions to "follow usual schedule" negate urgency (f).
- From **MX-mx09-h04**: Urgent request (f) alone maps to P2 unless higher-priority conditions are met.

## Execution Checklist
1. **Check for executive sender (e)**: If true, assign P0 immediately.
2. **Check for service failure (a)**, business impact (b), and no workaround (c): If all true, assign P0.
3. **Check for business impact (b)** and deadline (d): If both true, assign P1.
4. **Check for deadline (d)** or urgent request (f): If either true, assign P2.
5. **Default to P3** if none of the above conditions are met.

## Cautions
- Must strictly follow condition evaluation order (e first, then a+b+c, etc.)
- Do not assume command availability; use only facts from the email
- Feedback semantics require classification correctness only - incorrect labels only rule out the submitted label, not the correct one
- When multiple conditions are true, only the first in sequence determines the priority

Current observations and environment feedback always override this skill.