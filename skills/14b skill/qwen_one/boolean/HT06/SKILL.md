

### Reusable Skill for Hotel Selection

**Skill:**  
Evaluate the following conditions in order. Use the first true condition to select the hotel; if all are false, default to **Hechuan Hotel**.

1. **Condition A:**  
   If the lead guest's **first meeting** starts **strictly before 09:00** on the morning after check-in (i.e., `a = true`), **select Qinglan Hotel**.  
   *Supporting IDs:* H02 (correct), H10 (correct), H15 (correct), H17 (correct), H20 (correct).  

2. **Condition B:**  
   If the lead guest arrives by **train** (including high-speed or conventional) **and** the stay is **at least 3 consecutive nights** (i.e., `b = true` AND `c = true`), **select Yunbo Hotel**.  
   *Supporting IDs:* H02 (correct), H11 (correct).  

3. **Condition C:**  
   If the lead guest is on their **first visit** to the city **and** arrives at the hotel **at or after 22:00** on the check-in date (i.e., `e = true` AND `d = true`), **select Songting Hotel**.  
   *Supporting IDs:* H03 (correct), H15 (correct).  

4. **Default:**  
   If none of the above conditions are met, **select Hechuan Hotel**.  
   *Supporting IDs:* H07 (correct), H18 (correct).  

---

### Key Observations:  
- **Qinglan Hotel** is prioritized when the first meeting is early (a = true), regardless of other factors.  
- **Yunbo Hotel** is selected for train arrivals with 3+ nights (b & c = true).  
- **Songting Hotel** is reserved for first-time visitors arriving late (e & d = true).  
- **Hechuan Hotel** serves as the fallback when no conditions are met.  

### Unresolved Alternatives:  
- Some cases (e.g., H05, H19) involve overlapping conditions (e.g., `a = true` and `b = true`) where the correct hotel is not clearly determined by the above rules. Further refinement may be needed if these edge cases recur.