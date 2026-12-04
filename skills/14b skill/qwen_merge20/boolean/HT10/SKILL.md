

### Unified Decision Procedure for Hotel Selection

**Ordered Conditions and Hotel Mappings**  
Evaluate the following conditions in **this order**. The **first true condition** determines the hotel selection. If all are false, use the **default** (Qinglan Hotel).

1. **Condition a**: *Meeting starts strictly before 09:00 on the morning after check-in*  
   - **Hotel**: **Qinglan Hotel** (H04, H08, H10)  
   - **Exception**: If **b** (train arrival) is also true, **a** may map to **Songting Hotel** (H17, H20) or **Yunbo Hotel** (H18).  
   - **Conflict**: Sources conflict on **a**'s mapping (Hechuan, Songting, Qinglan, Yunbo). Prioritize **Qinglan Hotel** unless **b** is true.

2. **Condition d**: *Arrival at or after 22:00 on check-in date*  
   - **Hotel**: **Yunbo Hotel** (H03, H09) or **Songting Hotel** (H19).  
   - **Exception**: If **e** (first visit) is true, **d** may map to **Songting Hotel** (H19).  

3. **Condition b**: *Lead guest arrives by train (intercity)*  
   - **Hotel**: **Songting Hotel** (H17, H20) or **Yunbo Hotel** (H12).  
   - **Exception**: If **c** (3+ nights) is also true, **b AND c** → **Songting Hotel** (H17).  

4. **Condition c**: *Booking covers at least three consecutive nights*  
   - **Hotel**: **Qinglan Hotel** (H07, H11) or **Songting Hotel** (H17).  

5. **Condition e**: *First visit to the destination*  
   - **Hotel**: **Hechuan Hotel** (H01) or **Songting Hotel** (H19).  
   - **Exception**: If **d** is true, **e** may not override **d** (H19).  

6. **Default** (if all conditions are false):  
   - **Hotel**: **Qinglan Hotel** (H07, H11, H15).  

---

### Key Conflicts and Guidance  
- **Condition a** maps to **Qinglan Hotel** in most cases (H04, H08), but conflicts with **Songting** (H17), **Yunbo** (H18), and **Hechuan** (H01). Prioritize **Qinglan Hotel** unless **b** (train) is true.  
- **Condition d** and **e** both map to **Yunbo** or **Songting Hotel** depending on context (H03, H19).  
- **Condition b** maps to **Songting Hotel** (H17, H20) when combined with **c**, but **Yunbo Hotel** (H12) otherwise.  
- **Condition c** maps to **Qinglan Hotel** (H07, H11) or **Songting Hotel** (H17) based on other conditions.  

**Unresolved Alternatives**:  
- The exact priority of **a** vs. **b** when both are true.  
- The mapping of **e** (first visit) when **d** is false.  
- Whether **f** (group size) influences hotel selection in any case.  

**Final Rule**:  
- **First evaluate a** (early meeting). If true, select **Qinglan Hotel** unless **b** (train) is also true.  
- If **a** is false, evaluate **d** (arrival after 22:00) → **Yunbo Hotel** or **Songting Hotel**.  
- If **d** is false, evaluate **b** (train) → **Songting Hotel** or **Yunbo Hotel**.  
- Default to **Qinglan Hotel** otherwise.