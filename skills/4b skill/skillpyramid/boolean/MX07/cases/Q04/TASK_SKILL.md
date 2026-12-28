# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check if service failure (a) is true → P0.
2. If not, check if (customer business affected (b) AND no workaround (c)) OR deadline (d) → P1.
3. If not, check if sender is executive (e) OR urgent request (f) → P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in sequence, prioritizing service failure (a) over other factors.
- **MX-mx07-h05**: Standardized condition-checking process for service failure, customer impact, and urgent requests.
- **MX-mx07-h06**: Similar logic for prioritizing urgent requests and executive status.
- **MX-mx07-h09**: Shared evaluation sequence for service failure scenarios.

## Execution Checklist
- **Check a (service failure)**: The email reports a service failure (true).
- **Check (b AND c) OR d**: Customer business affected (true) and no workaround (false) → false. Deadline stated (false) → false.
- **Check e OR f**: Sender is executive (true) OR urgent request (true) → true.
- **Default to P3**: Not applicable since a is true.

## Cautions
- Conditions must be evaluated in strict order: a → (b AND c) OR d → e OR f.
- Urgent requests (f) override all conditions except service failure (a).
- Workaround availability (c) takes precedence over customer impact (b) in the second condition.
- Ensure all six facts (a-f) are used exactly once across the three conditions.

Current observations and environment feedback always override this skill.