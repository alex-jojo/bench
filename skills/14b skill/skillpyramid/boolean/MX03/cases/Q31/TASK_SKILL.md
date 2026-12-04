# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) according to organizational policy based on service status, customer impact, workaround availability, deadlines, and sender urgency.

## Possible Strategies
1. Check for executive urgency override (e AND f) first
2. Evaluate service impact with deadlines (b AND d) when workaround is unavailable (c)
3. Apply default priority based on deadline presence and workaround availability

## Retrieved Lessons
- **executive-urgent-action-p0**: Assign P0 when sender is executive (e) and explicitly requests urgent action (f)
- **MX-mx03-h07**: When workaround is available (¬c) and deadline exists (d), check if business impact (b) AND no workaround (c) are true - if not, assign P3
- **MX-mx03-h04**: P0 applies when no workaround is available (c) or executive urgency (e AND f) is present

## Execution Checklist
1. [Check e (sender is executive)] - False (sender is Project Specialist)
2. [Check f (urgent request)] - False (asked to follow usual schedule)
3. [Check a (service failure)] - False (service is normal)
4. [Check b (business impact)] - True (customer work blocked)
5. [Check c (no workaround)] - False (workaround available)
6. [Check d (deadline)] - True (Nov 10 09:00)
7. Since e AND f is false, check if ¬c (workaround available) AND (d OR f) is true
8. Confirm b is true but c is false, so apply rule from MX-mx03-h07: assign P3
9. No higher priority conditions apply, use default P3

## Cautions
- Strictly follow condition evaluation order
- Do not assume command availability for classification
- Verify deadline parsing accuracy (Nov 10 09:00 is valid)
- Executive urgency override (e AND f) takes precedence over all other conditions

Current observations and environment feedback always override this skill.