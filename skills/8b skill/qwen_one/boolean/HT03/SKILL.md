

```markdown
## Skill: Hotel Selection Based on Travel Conditions

### Rule Mapping
1. **First Visit + Train Arrival**: If the lead guest is visiting the city for the first time (`e = true`) and arrives by train (`b = true`), **Songting Hotel** is selected.
2. **Late Arrival (≥22:00)**: If the hotel arrival is at or after 22:00 on the check-in date (`d = true`), **Qinglan Hotel** is selected.
3. **Early Meeting (<09:00)**: If the first meeting starts strictly before 09:00 on the day after check-in (`a = true`), **Hechuan Hotel** is selected.
4. **Default**: If none of the above conditions apply, **Yunbo Hotel** is selected.

### Key Patterns
- **Songting Hotel** is prioritized for first-time visitors arriving by train, even if arrival is late (e.g., H01, H08, H09, H10).
- **Qinglan Hotel** is chosen when arrival is late (`d = true`) but not explicitly tied to first visit or train arrival (e.g., H07, H16).
- **Hechuan Hotel** is selected for early meetings (`a = true`), though exceptions exist (e.g., H16).
- **Yunbo Hotel** serves as the default for scenarios not covered by the first three rules (e.g., H11, H13).

### Unresolved Alternatives
- **Conflict in Late Arrival**: H07 (e=true, b=true, d=true) selects Qinglan, contradicting the first rule. This may indicate additional factors (e.g., stay duration or group size) influence the choice.
- **Train vs. Flight**: H02 (b=true, d=true) selects Yunbo, suggesting train arrival alone is insufficient to trigger Songting in all cases.
```