# L1 Skill Library

## MX05-001

The skill is to prioritize emails with **either a service failure and customer impact (a AND b)** or **a deadline combined with an explicit urgent request (d AND f)** as **P0**. If neither condition is met, evaluate the next criteria. This rule aligns with the observed cases where deadlines and urgency (d AND f) or critical service issues (a AND b) directly drive the highest priority.

**Testable condition**:\
If **(a AND b) OR (d AND f)** is true, assign **P0**.\
Otherwise, if **(a OR b) OR (c AND d)** is true, assign **P1**.\
Otherwise, if **e AND (a OR b)** is true, assign **P2**.\
Default: **P3**.\

This rule ensures P0 is reserved for scenarios where both a service failure and customer impact exist (a AND b) or when a deadline is tied to an urgent request (d AND f), reflecting the urgency and criticality of the issue.

## MX05-002

The skill is: **If the email reports a service failure (a) and the customer's business is affected (b), or if a deadline is stated (d) and the sender is an executive (e), or if the sender explicitly requests urgent action (f), then prioritize as P0.** This condition captures the most urgent scenarios by combining critical facts (service failure + business impact, deadline + executive involvement, or explicit urgency) to trigger the highest priority. Other conditions (e.g., no workaround, deadline alone, or executive status) would map to lower priorities (P1-P3) if the first condition is unmet. The rejection of "P1" in the example confirms that P0 is the correct label when multiple high-impact facts (a, b, d, e, f) are true.

## MX05-003

The skill is determined by evaluating the email's facts in sequence, prioritizing urgency based on critical factors. If the email reports a service failure (a), customer impact (b), and no workaround (c), it is P0. If there's a deadline (d) or an urgent request (f), it is P1. If the sender is an executive (e), it is P2. Otherwise, default to P3. This rule aligns with the examples where P2 was incorrect, as the correct labels would be P0 (for critical failures with no workaround) or P1 (for urgent deadlines). The skill ensures higher priority for service failures with no workaround and executive involvement, while deadlines and urgency also elevate priority.

**Testable Condition**:\
If (a AND b AND c) → P0.\
Else if (d OR f) → P1.\
Else if e → P2.\
Else → P3.

## MX05-004

The reusable skill is to prioritize emails based on the presence of urgent requests (f) first, followed by executive involvement (e) or deadlines (d), then service failures (a), business impact (b), or no workaround (c). If none apply, default to P3.\

**Skill:**\
If the email explicitly requests urgent or immediate action (f), assign **P0**. Otherwise, if the sender is an executive (e) or a deadline is stated (d), assign **P1**. If the service is failing (a), customer’s business is affected (b), or no workaround exists (c), assign **P2**. If none of these conditions are met, default to **P3**.\

**Testable Condition:**\
The priority is determined by the first true condition in this order:\
1. **f** (urgent/immediate action) → **P0**\
2. **e** (executive) **OR** **d** (deadline) → **P1**\
3. **a** **OR** **b** **OR** **c** (service failure, business impact, no workaround) → **P2**\
4. Default → **P3**\

This rule prioritizes urgency, executive involvement, deadlines, and critical issues over less severe factors.

## MX05-005

The reusable skill is: **Assign P0 if the email reports a service failure (a) and includes a stated deadline (d), regardless of whether the customer's business is affected (b) or a workaround is available (c).** This rule prioritizes urgency when both a critical service issue and an explicit deadline are present, ensuring immediate attention to prevent missed commitments.

**Testable condition:** If `a` (service failure) is true **and** `d` (deadline) is true, then the priority is **P0**. This overrides other factors like customer impact (b) or workaround availability (c), as the combination of a failure and a deadline signals high urgency.

## MX05-006

The reusable skill is to prioritize emails based on the following ordered conditions:\
1. **P0** if the email reports a service failure (a) **and** the customer's business is affected (b).\
2. **P1** if the email states a deadline (d), the sender is an executive (e), or explicitly requests urgent/immediate action (f).\
3. **P2** if the email reports no workaround is available (c).\
4. **P3** as the default if none of the above conditions apply.\

This rule aligns with the examples:\
- The second email (P0) meets **a** and **b**.\
- The first and third emails (P1) trigger **e** or **f**.\
- The third email (P1) does not meet **a** or **b** but triggers **e** and **f**.\
- The first email (P1) meets **c** but is overridden by **e**.\
- The default (P3) applies only if none of the conditions are true.\

This skill ensures urgency is prioritized by critical factors (service failure + impact, deadlines, executive involvement, or urgency) before addressing workarounds or routine issues.

## MX05-007

The skill is: If the sender is an executive (e) or the email explicitly requests urgent action (f), then the priority is P2. This condition captures the cases where urgency is signaled by either the sender's authority or an explicit call to action, overriding default lower priorities.

**Testable condition**:\
If (e OR f) is true, then the priority is P2.\
This rule aligns with the examples where both emails (one from an executive and one with an urgent request) were correctly labeled P2, and it excludes P0/P1 by ensuring no service failure (a), business impact (b), or deadline (d) overrides this logic.

## MX05-008

The reusable skill identifies that **P3 is assigned when the sender is an executive (e) and the customer's business is affected (b)**, but **no urgent request (f)** or **deadline (d)** is explicitly stated. This aligns with the examples where executives (e) and blocked customer work (b) are present, yet the priority defaults to P3 due to the absence of urgent deadlines or explicit urgency. The skill prioritizes P3 when executives report blocked customer work without additional urgency or deadlines, ensuring lower-priority handling unless higher urgency conditions (like f or d) are explicitly confirmed.

**Testable Condition:** If the sender is an executive (e) and the customer's business is affected (b), and neither an explicit urgent request (f) nor a deadline (d) is stated, then assign **P3**. Otherwise, evaluate higher-priority conditions (e.g., f or d) first.

This rule avoids over-prioritizing executive reports without clear urgency, ensuring P3 remains the default for non-urgent executive communications affecting customer work.
