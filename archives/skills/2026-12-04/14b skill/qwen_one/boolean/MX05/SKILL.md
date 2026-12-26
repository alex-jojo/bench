

### Reusable Skill for Email Priority Assignment

**Priority Rule:**
- **P0** if the email reports a **service failure (a)**, the **customer's business is affected (b)**, a **deadline is stated (d)**, and a **workaround is available (¬c)**.
- **P1** if the email reports a **service failure (a)**, the **customer's business is affected (b)**, a **deadline is stated (d)**, and **no workaround is available (c)**.
- **P2** if the **sender is an executive (e)** and the **customer's business is affected (b)** but **no deadline is stated (¬d)** or **no urgent request (¬f)**.
- **P3** otherwise (default).

**Supporting Trajectories:**
- **H01**: Executive sender (e), no deadline (¬d), no urgent request (¬f) → P2.
- **H07**: Service failure (a), customer affected (b), deadline (d), no workaround (c) → P1.
- **H17**: Service failure (a), customer affected (b), deadline (d), workaround exists (¬c) → P0.
- **H05**: Customer affected (b), urgent request (f), no deadline (¬d) → P3.

**Unresolved Alternatives:**
- Cases where **e** and **f** are both true may require further clarification on how urgency from an executive overrides other factors.
- Emails with **c** and **d** but **¬a** or **¬b** may not align cleanly with the current rules.