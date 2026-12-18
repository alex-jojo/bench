

```markdown
## Skill: Priority Determination Based on Email Content

**Conditions in Order:**
1. **Service Failure & Customer Impact (a AND b):** If the email reports a service failure (a) and the customer's business is affected (b), prioritize **P0**.
2. **No Workaround or Deadline (c OR d):** If no workaround exists (c) or a deadline is stated (d), prioritize **P1**.
3. **Executive Sender or Urgent Request (e OR f):** If the sender is an executive (e) or explicitly requests urgent action (f), prioritize **P2**.
4. **Default:** If none of the above conditions are met, prioritize **P3**.

**Priority Logic:**
- Evaluate conditions in order. The first true condition determines the priority.
- **Service failures (a)** and **customer impact (b)** take precedence over deadlines (d), workarounds (c), or sender role (e/f).
- **Deadlines (d)** and **urgent requests (f)** are secondary to service failures and customer impact.
- **Executive status (e)** and **urgent requests (f)** are evaluated only if earlier conditions are false.

**Instance-Specific Guidance:**
- **P0** is the highest priority for service failures with customer impact.
- **P1** applies to critical issues like no workaround or tight deadlines, even without customer impact.
- **P2** is for urgent requests or executive involvement, but only if earlier conditions are unmet.
- **P3** is the default for routine issues with no urgent factors.

**Unresolved Conflicts:**
- **Deadline (d) vs. Service Failure (a):** Some cases (e.g., H04) suggest deadlines alone may trigger P0, but this is ambiguous. Prioritize service failures over deadlines unless explicitly stated otherwise.
- **Executive (e) vs. Urgent Request (f):** Executive status (e) alone does not override P1/P2 unless paired with deadlines or urgent requests.
- **Ambiguity in Condition Mapping:** The exact mapping of facts to conditions (e.g., d → P0, f → P1) requires further validation in edge cases.
```