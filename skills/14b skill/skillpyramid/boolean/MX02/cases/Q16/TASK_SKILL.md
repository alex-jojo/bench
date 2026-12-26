# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured evaluation of service failure, business impact, workaround availability, deadlines, executive sender status, and urgent requests.

## Possible Strategies
Evaluate the email against six predefined facts (a-f) using three ordered conditions. Apply the first matching condition to assign priority. Default to P3 if no conditions match.

## Retrieved Lessons
- **mx-email-priority-evaluation-schema**: Structured evaluation of service failure, workaround availability, and deadlines. Priority is determined by the first matching condition among (a AND b AND c) → P0, (a AND b) → P0, (d AND f) → P0, etc.
- **mx-priority-evaluation-logic**: Urgency assessment based on sender role and explicit requests. A deadline (d) alone does not justify P1 unless paired with other urgent factors (e.g., f or c).
- **MX-mx02-h07**: Customer impact and project specialist communication patterns. A deadline (d) and sender's authority (even if not explicitly "executive") may trigger P0, though this requires clarification on role definitions.

## Execution Checklist
1. **Parse email content** for the six facts:
   - a = Service failure? (False: "internal processing service is running normally")
   - b = Business impact? (True: "customer's work is blocked")
   - c = No workaround? (False: "workaround is available")
   - d = Deadline specified? (False: "no delivery date or completion deadline")
   - e = Executive sender? (False: "Project Specialist" role not explicitly labeled as executive)
   - f = Urgent request? (True: "This is urgent. Please act immediately...")

2. **Evaluate conditions in sequence**:
   - **Condition 1**:
     - (a AND b AND c) → False
     - (a AND b) → False
     - (d AND f) → False
     - (c AND d) → False
     - (d AND f) → False
   - **Condition 2**:
     - (e AND f) → False
     - (c AND d) → False
     - (f) → True → Assign **P2**
   - **Condition 3**:
     - (d) → False
     - (e) → False
   - **Default**: P3 (not reached due to Condition 2 match)

3. **Apply priority**:
   - **P2** is assigned because the email explicitly requests urgent action (f is true) and no higher conditions apply.

## Cautions
- **Strictly follow condition evaluation order**: Conditions must be evaluated in sequence (1 → 2 → 3). Do not skip or reorder.
- **Avoid assuming sender roles**: The sender is a "Project Specialist," but the policy defines "executive" as a separate fact. Do not infer e unless explicitly stated.
- **Do not infer facts**: Use only the facts explicitly stated in the email. For example, the absence of a deadline (d) must be confirmed directly from the email content.
- **Deadline (d) alone does not justify P1**: A deadline must be paired with other urgent factors (e.g., f or c) to trigger higher priority levels.

Current observations and environment feedback always override this skill.