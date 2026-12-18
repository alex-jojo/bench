# Priority Assignment for Email Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign **P0**, **P1**, **P2**, or **P3** priority based on the email's content, following the organization's policy.

## Possible Strategies
1. **Check for service failure (a):** If the email explicitly reports a service failure, assign **P0**.
2. **Check for customer impact with no workaround (b AND c):** If the customer's business is affected and no workaround exists, assign **P0**.
3. **Check for deadline, executive sender, or urgent action (d/e/f):** If any of these conditions are met, assign **P1**.
4. **Default:** If none of the above conditions are met, assign **P3**.

## Retrieved Lessons
- **Service failure (a):** Explicit service failure reports trigger **P0** (e.g., "system downtime").
- **Customer impact with no workaround (b AND c):** Blocked customer operations with no workaround trigger **P0**.
- **Deadline (d), executive sender (e), or urgent action (f):** These conditions trigger **P1**.
- **Default (P3):** Used when none of the above conditions apply.

## Execution Checklist
- **Check for service failure (a):** Look for explicit service failure mentions (e.g., "system failure").
- **Check for customer impact (b) and no workaround (c):** Confirm the customer's work is blocked and no workaround is available.
- **Check for deadline (d), executive sender (e), or urgent action (f):** Look for explicit deadlines, executive sender titles, or urgent requests.
- **Assign priority:** 
  - **P0** if a or (b AND c) is true.
  - **P1** if d/e/f is true.
  - **P3** if all are false.

## Cautions
- **Deadline (d) overrides other conditions** only if explicitly stated and evaluated after service failure (a) and customer impact (b AND c).
- **Executive sender (e) and urgent action (f)** are secondary factors and only override if higher-priority conditions (a or b AND c) are false.
- **Workaround availability (c) negates customer impact (b)** when evaluating (b AND c).
- **Do not assign P0** unless a or (b AND c) are explicitly met.

Current observations and environment feedback always override this skill.