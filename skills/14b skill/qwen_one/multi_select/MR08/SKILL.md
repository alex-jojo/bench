

### Skill: Device Setup Policy for Meetings

**Rules for Required Devices:**

1. **Always Required:**
   - **a (Main lighting)** and **b (Door occupancy sign)** are **always enabled** regardless of meeting attributes.

2. **Conditional Requirements:**
   - **d (Video conferencing terminal)** is required if **remote_attendees** is true **or** **training** is true.
   - **e (Lectern amplification)** is required if **training** is true.
   - **c (Projector)** is required if **presentation** is true.
   - **f (Shared whiteboard link)** is required if **breakout_groups** is true.

3. **Exclusions:**
   - **x (Background music)** and **y (Decorative lights)** are **never required** in any scenario.

---

**Applicability and Evidence:**

- **a and b** are always required. In all successful episodes (e.g., R01, R08, R18), these were enabled. Missing them (e.g., R05, R17) caused failure.
- **d** is required for **remote_attendees** or **training**. Confirmed in R01 (remote_attendees + training), R03 (training), and R04 (remote_attendees). Enabling d unnecessarily (e.g., R02) led to failure.
- **e** is tied to **training**. Enabled in R01, R03, R12, and failed when missing in R05.
- **c** is required for **presentation**. Enabled in R03, R08, R10, and failed when missing in R06.
- **f** is required for **breakout_groups**. Enabled in R09, R14, R20, and failed when missing in R02.
- **x and y** were never required in successful episodes (e.g., R04, R15), and their inclusion caused failures.

---

**Unresolved Cases:**
- No evidence suggests **large_meeting** affects device requirements beyond a and b.
- No counterexamples found for the above rules. All failures stemmed from violating these conditions.