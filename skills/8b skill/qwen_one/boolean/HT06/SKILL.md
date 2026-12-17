

```markdown
## Skill: Hotel Selection Based on Trip Conditions

**Guidance:**  
Use the following priority order to determine the contract hotel:  
1. **Condition a (Meeting before 09:00):** If true, select **Qinglan Hotel**.  
2. **Condition e (First visit to city):** If true, select **Songting Hotel**.  
3. **Condition f (≥2 travelers):** If true, select **Yunbo Hotel**.  
4. **Condition d (Arrival after 22:00):** If true, select **Qinglan Hotel**.  
**Default:** If all above are false, select **Hechuan Hotel**.

**Unresolved Alternatives:**  
- **Condition b (Train arrival)** might influence outcomes in cases where multiple conditions are true (e.g., H02 vs. H11).  
- **Condition c (3 consecutive nights)** could interact with other factors (e.g., H05, H15).  
- **Condition d** may override other conditions if not explicitly prioritized.  

**Supporting Trajectory IDs:**  
- H02 (a → Qinglan), H03 (e → Songting), H05 (f → Yunbo), H10 (d → Qinglan), H14 (e → Hechuan), H15 (e → Qinglan).  
```