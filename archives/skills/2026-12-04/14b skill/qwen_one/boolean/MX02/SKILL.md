

### Skill: Determine Email Priority Based on Urgency and Impact

**Guidance for Future Cases:**

- **P0 (Highest Urgency):** Assign if the email explicitly states a **deadline** (`d`) **and** the **sender is an executive** (`e`). This combination indicates critical time-sensitive action required from leadership.
- **P1 (High Urgency):** Assign if there is a **deadline** (`d`) **and** the **customer's business is affected** (`b`) **or** the **sender explicitly requests urgent action** (`f`). This reflects moderate urgency with potential business impact or direct urgency.
- **P2 (Medium Urgency):** Assign if the **service has failed** (`a`) **and** the **customer's business is unaffected** (`b`), **or** the **sender explicitly requests urgent action** (`f`) **but** no deadline is stated (`d`). This covers non-critical service issues or urgency without a deadline.
- **P3 (Low Urgency):** Default to **P3** if none of the above apply. This includes cases where the service is normal, no deadline, and no urgency is explicitly requested.

**Unresolved Alternatives:**
- The interaction between `a` (service failure) and `c` (no workaround) may influence priority in edge cases not fully covered by the above rules. For example, if `a` is true, `c` is true, and `d` is false, the priority could vary depending on other factors like `f` or `b`.

**Supporting Trajectory IDs:**
- H01, H03, H05, H11, H15, H17, H19, H20 (used to infer urgency, deadlines, and sender roles).