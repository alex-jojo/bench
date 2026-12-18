

```markdown
## Decision Procedure for Hotel Selection

### Condition Priority Order
1. **Condition a** (Meeting before 09:00 on the day after check-in)
2. **Condition b** (Train intercity leg)
3. **Condition c** (≥3 consecutive nights)
4. **Condition d** (Arrival ≥22:00 on check-in date)
5. **Condition e** (First visit)
6. **Condition f** (≥2 travelers)

### Condition-to-Hotel Mapping
- **Condition a**: Conflicting mappings observed. Historical feedback rules out **Hechuan Hotel** (H01, H10, H14, H16). Possible hotels: **Songting**, **Yunbo**, or **Qinglan**. No definitive rule.
- **Condition b**: Conflicting mappings observed. **Yunbo Hotel** (H12, H17) and **Songting Hotel** (H20) both claimed. No definitive rule.
- **Condition c**: Consistently mapped to **Qinglan Hotel** (H07, H11, H19). 
- **Condition d**: No direct mapping. Feedback rules out **Hechuan Hotel** (H13, H15).
- **Condition e** and **f**: No direct mapping. Used only in default scenarios.

### Default Rule
If all three conditions (a–c) are false, prioritize hotels based on **d**, **e**, or **f**. Historical examples suggest **Yunbo Hotel** (H19) is a possible default for first-time visitors with late arrivals.

### Conflicts and Unresolved Alternatives
- **Condition a** maps to multiple hotels, but **Hechuan Hotel** is invalid for this condition.
- **Condition b** maps to **Yunbo** or **Songting**, but no consensus.
- **Condition c** is reliably mapped to **Qinglan Hotel**.
- **Condition d** and **e** influence defaults but lack explicit hotel rules.

### Guidance
- **Prioritize condition a** if true, but verify against historical feedback (e.g., avoid **Hechuan Hotel**).
- **Use condition c** as a reliable fallback for **Qinglan Hotel**.
- **Default to Yunbo Hotel** when conditions a–c are false and **e** or **d** are true.
- Resolve conflicts by testing overlapping conditions (e.g., a and b) against new data.
``` 

This skill acknowledges conflicting mappings while prioritizing conditions with consistent evidence (e.g., **c → Qinglan**). It emphasizes the need for further data to resolve ambiguities in **a**, **b**, and **d** mappings.