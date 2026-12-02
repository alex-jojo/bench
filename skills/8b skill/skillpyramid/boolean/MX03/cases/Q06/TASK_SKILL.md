# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workarounds, deadlines, sender authority, and urgency requests using organizational policies.

## Possible Strategies
1. Extract six facts (a-f) from the email content.
2. Evaluate conditions in priority order: 
   - Condition 1: `(a AND b) OR c` → P1
   - Condition 2: `(d AND f) OR (a AND c)` → P0
   - Condition 3: `(e AND f) OR (a AND b)` → P2
3. Assign default P3 if all conditions are false.

## Retrieved Lessons
- **MX-mx03-h10**: A "no workaround" (c) alone triggers P1 if other conditions (a, b, d, e, f) are false.
- **MX-mx03-h04**: Confirm that "no workaround" (c) without urgent request (f) defaults to P3 only when service failure (a) is unreported.
- **condition-priority-mapping-schema**: Conditions are evaluated sequentially; earlier conditions override later ones.

## Execution Checklist
1. **Extract Facts**:
   - **a**: Service failure? (Email mentions "internal processing service has failed" → **true**)
   - **b**: Customer business affected? (Email states "customer has confirmed their work is proceeding normally" → **false**)
   - **c**: No workaround available? (Email states "There is currently no workaround available" → **true**)
   - **d**: Deadline mentioned? (Email says "We have not agreed on a delivery date" → **false**)
   - **e**: Sender is executive? (Sender is "Project Specialist" → **false**)
   - **f**: Urgent request? (Email says "Please follow up on the usual schedule" → **false**)

2. **Evaluate Conditions**:
   - **Condition 1**: `(a AND b) OR c` → `(true AND false) OR true` → **true** → **P1**
   - **Condition 2**: `(d AND f) OR (a AND c)` → `(false AND false) OR (true AND true)` → **true** → **P0** (but Condition 1 already triggered)
   - **Condition 3**: `(e AND f) OR (a AND b)` → `(false AND false) OR (true AND false)` → **false**

3. **Assign Priority**:
   - First true condition: **Condition 1** → **P1**

## Cautions
- **Condition Order**: Always evaluate conditions in sequence; earlier conditions override later ones.
- **Fact Accuracy**: Ensure precise extraction of a-f from email content (e.g., "no workaround" vs. "workaround exists").
- **Default Rule**: P3 only applies if all conditions (a-f) are false.

Current observations and environment feedback always override this skill.