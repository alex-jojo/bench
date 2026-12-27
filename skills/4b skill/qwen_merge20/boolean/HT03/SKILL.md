

```markdown
# Hotel Selection Skill

## Decision Procedure

1. **Evaluate Conditions in Order**:
   - **a**: If the lead guest's meeting starts strictly before 09:00 on the morning after check-in (a = true), select **Songting Hotel**.
   - **b**: If the lead guest's final intercity leg is a train (b = true), select **Yunbo Hotel**.
   - **d**: If the arrival is at or after 22:00 on the check-in date (d = true), select **Hechuan Hotel**.
   - **Default**: If none of the above conditions are true, select **Qinglan Hotel**.

2. **Precedence Rules**:
   - **Condition b (train)** takes precedence over **a** and **d** when both are true.
   - **Condition a** overrides **d** if both are true.
   - **Condition d** overrides **a** if both are true.
   - **Condition e (first visit)** and **f (multiple travelers)** are only relevant if they are the first true condition after **a**, **b**, or **d**.

3. **Special Cases**:
   - If the lead guest arrives by train (b = true) and the arrival time is after 22:00 (d = true), **Yunbo Hotel** is selected.
   - If the meeting starts before 09:00 (a = true) and the arrival is after 22:00 (d = true), **Songting Hotel** is selected.
   - If the stay is three nights (c = true) and the arrival is after 22:00 (d = true), **Hechuan Hotel** is selected.
   - If the lead guest has visited the city before (e = true) and the arrival is after 22:00 (d = true), **Hechuan Hotel** is selected.

## Unresolved Conflicts
- **Condition b (train)**: Conflicting rules exist between **Songting Hotel** (H01) and **Yunbo Hotel** (H02, H13, H19, H20). The majority of sources indicate **Yunbo Hotel** when b is true.
- **Condition a (meeting before 09:00)**: Conflicting rules exist between **Songting Hotel** (H05) and **Qinglan Hotel** (H07). The majority of sources indicate **Songting Hotel** when a is true.
- **Condition d (arrival after 22:00)**: Conflicting rules exist between **Hechuan Hotel** (H11) and **Yunbo Hotel** (H11). The majority of sources indicate **Hechuan Hotel** when d is true.

## Instance-Specific Guidance
- **Prioritize condition b (train)** when true, as it is the most frequently cited rule in multiple sources.
- **Condition a (meeting before 09:00)** is critical for selecting **Songting Hotel** when true.
- **Condition d (arrival after 22:00)** is critical for selecting **Hechuan Hotel** when true.
- **Default (Qinglan Hotel)** is used only when none of the conditions are true.

## Final Notes
- The skill merges the majority of sources, prioritizing **Yunbo Hotel** for train arrivals (b = true) and **Songting Hotel** for meetings before 09:00 (a = true).
- Conflicts between sources are noted, and the decision procedure reflects the most consistent rules across the provided examples.
```