# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadline, executive sender, and urgent request conditions.

## Possible Strategies
1. Check for service failure (a), customer impact (b), and no workaround (c) simultaneously.
2. Evaluate deadline (d), executive sender (e), or urgent request (f) if prior conditions fail.
3. Default to P3 if none of the conditions apply.

## Retrieved Lessons
- **MX-mx04-h02** confirms that a service failure (a), customer impact (b), and no workaround (c) together trigger **P0**.
- **MX-mx04-h06** shows that an explicit urgent request (f) directly elevates priority to **P0**, overriding other conditions.
- **MX-mx04-h11** establishes that a stated deadline (d) maps to **P2**, but this is secondary to urgent requests (f).
- **MX-mx04-h17** highlights that deadlines (d) can override service failures (a) if both are present, but this requires explicit policy confirmation.
- **MX-mx04-h07** confirms that urgent requests (f) take precedence over deadlines (d), directly mapping to **P0**.
- **MX-mx04-h04** illustrates that if all three conditions (a, b, c) are false, the default (d, e, f) applies, but this case rules out **P2** as incorrect.

## Execution Checklist
1. **Identify service failure (a):** "internal processing service has failed" → **true**.
2. **Check customer impact (b):** "customer has confirmed their work is proceeding normally" → **false**.
3. **Verify workaround availability (c):** "no workaround available" → **true**.
4. **Detect deadline (d):** "no agreed delivery date or completion deadline" → **false**.
5. **Identify executive sender (e):** "Project Specialist" → **false**.
6. **Check urgent request (f):** "Please follow up on the usual schedule" → **false**.

**Condition Evaluation:**
- **Condition 1 (a AND b AND c):** True AND False AND True → **False**.
- **Condition 2 (d OR e OR f):** False OR False OR False → **False**.
- **Condition 3 (e OR f):** False OR False → **False**.
- **Default (P3):** All conditions false → **P3**.

## Cautions
- Conditions must be evaluated in strict order. Avoid assuming missing facts from other benchmarks.
- The presence of a deadline (d) or executive sender (e) does not override service failure (a) unless explicitly stated in policy.
- Ensure all six facts (a-f) are used exactly once across conditions.
- If urgent request (f) is absent, prioritize based on service failure (a), customer impact (b), and workaround (c) only.

Current observations and environment feedback always override this skill.