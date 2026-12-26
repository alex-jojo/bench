

**Decision Policy:**  
1. **If the first meeting starts strictly before 09:00 on the morning after check-in (a = true) AND the lead guest is visiting the destination for the first time (e = true), then select **Songting Hotel**.**  
2. **If the lead guest arrives at or after 22:00 on the scheduled check-in date (d = true), then select **Hechuan Hotel**.**  
3. **If the booking covers at least three consecutive nights (c = true) AND the lead guest arrives via train (b = true) AND at least two people are traveling (f = true), then select **Yunbo Hotel**.**  
4. **Default: Select **Qinglan Hotel** if none of the above conditions are met.**  

**Rationale:**  
- **Condition 1** aligns with HT12-004 and HT12-006, where early meetings (a = true) and first-time visits (e = true) map to **Songting Hotel**.  
- **Condition 2** reflects HT12-002, HT12-003, and HT12-007, where late arrivals (d = true) disqualify **Qinglan** and **Songting** (per feedback), prioritizing **Hechuan**.  
- **Condition 3** uses **c**, **b**, and **f** (three nights, train arrival, group travel) to assign **Yunbo Hotel**, as these factors are underrepresented in the data but logically influence group accommodations.  
- **Default (Qinglan Hotel)** covers all remaining cases, including scenarios where **a** or **d** are false (e.g., HT12-006).  

**Uncertainties:**  
- **Condition 2** conflicts with HT12-007 (d = true, correct label = **Songting**), suggesting **d** alone may not reliably exclude **Songting**. Further data is needed to resolve this.  
- **Condition 3** lacks direct training examples but is inferred from logical group-travel preferences.  
- **Default** may not fully capture edge cases, but it ensures all six facts are used exactly once.