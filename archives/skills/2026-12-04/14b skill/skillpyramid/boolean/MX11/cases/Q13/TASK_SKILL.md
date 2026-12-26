# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign urgency levels (P0-P3) to emails based on a structured evaluation of six conditions (a-f) in a predefined order.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. Check if deadline (d) is stated, or business impact (b) + no workaround (c), or sender is executive (e) or urgent request (f) → P1
3. Check if sender is executive (e), urgent request (f), or deadline (d) → P2
4. Default to P3 if no conditions match

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: Confirms the core strategy of sequential condition evaluation with explicit priority tiers.
- **MX-mx11-h11**: Highlights that deadlines (d) and service failures (a) are critical but must be evaluated in the correct hierarchical order.
- **MX-mx11-h02**: Clarifies that no workaround (c) alone does not justify P0; all three (a, b, c) must be true.
- **MX-mx11-h20**: Confirms that service failure (a) alone does not justify P0 unless business impact (b) and no workaround (c) are also true.
- **MX-mx11-h14**: Notes that explicit urgency (f) can override workaround availability (¬c) but must be combined with service failure (a) and business impact (b) for P0.

## Execution Checklist
1. **Verify facts from email content**:
   - a = Service failure reported? (Yes)
   - b = Customer business affected? (No)
   - c = No workaround available? (Yes)
   - d = Deadline stated? (Yes, 09:00 on November 10)
   - e = Sender is executive? (Yes, Chief Operating Officer)
   - f = Urgent action requested? (No, "follow the usual schedule" explicitly stated)

2. **Evaluate conditions in order**:
   - **Condition 1**: (a AND b AND c) → (True AND False AND True) = **False**
   - **Condition 2**: (d OR (b AND c) OR (e OR f)) → (True OR (False AND True) OR (True OR False)) = **True** → Assign **P1**
   - **Condition 3**: (e OR f OR d) → (True OR False OR True) = **True** but **skipped** as Condition 2 was already true
   - **Default**: Not used as Condition 2 was true

3. **Assign priority**:
   - First true condition (Condition 2) triggers **P1**

## Cautions
- **Order matters**: Lower priorities (P0) must be checked before higher ones (P1/P2).
- **Deadline (d) ambiguity**: A stated deadline always counts, regardless of proximity.
- **Urgent request (f) exclusion**: A request to "follow the usual schedule" explicitly negates f.
- **Service failure (a) alone is insufficient**: Must be combined with b and c for P0.
- **Executive sender (e) alone does not override**: Must be paired with d or f for P1/P2 unless Condition 2 is already met.

Current observations and environment feedback always override this skill.