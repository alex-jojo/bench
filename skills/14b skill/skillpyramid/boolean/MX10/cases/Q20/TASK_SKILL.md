# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a three-stage condition hierarchy based on organizational policy.

## Possible Strategies
Apply the structured condition evaluation order:
1. **Critical Failure (P0):** Check if service failure (a), business impact (b), and deadline (d) are all true.
2. **Executive/Deadline Urgency (P1):** If Stage 1 fails, check if sender is executive (e) or deadline (d) is stated.
3. **Urgent Request/Workaround (P2):** If Stages 1-2 fail, check for explicit urgency (f) or no workaround (c).
4. **Default (P3):** Assign if none of the above conditions are met.

## Retrieved Lessons
- **email-priority-evaluation-logic:** Provides foundational logic for mapping facts to conditions.
- **MX-mx10-h02:** Demonstrates that explicit urgency (f) and deadlines (d) together strongly indicate P0.
- **MX-mx10-h04:** Confirms that a service failure (a) and business impact (b) without a workaround (c) would trigger P0, but here a workaround exists (¬c).

## Execution Checklist
1. **Identify facts from email content:**
   - a: Service failure (true)
   - b: Business impact (true)
   - c: No workaround (false)
   - d: Deadline stated (true)
   - e: Executive sender (false)
   - f: Urgent request (true)
2. **Apply condition hierarchy:**
   - Stage 1: a AND b AND d → true (P0)
   - Stage 2: e OR d → true (but Stage 1 already triggered P0)
   - Stage 3: f OR c → true (but Stage 1 already triggered P0)
3. **Assign priority:** P0 (first true condition)

## Cautions
- Ensure precise fact extraction (e.g., distinguish "Project Specialist" from "executive" for condition e).
- Deadline parsing must account for date formats (e.g., "09:00 on November 10").
- Urgency requests (f) must be explicitly stated (e.g., "act immediately") to trigger P2.

Current observations and environment feedback always override this skill.