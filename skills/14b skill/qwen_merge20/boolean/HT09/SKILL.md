

```markdown
### **Hotel Selection Decision Procedure (Instance-Specific Skill)**

#### **Ordered Conditions and Mapping**
1. **Condition a**: If the meeting starts strictly before 09:00 on the morning after check-in (a = true), select **Yunbo Hotel**.  
   - *Supported by H07, H11, H17* (though H16 rules out Songting when a is true).  
   - *Conflict*: H02 and H11 map a to Songting, but H07 and H17 map a to Yunbo.  

2. **Condition d**: If the lead guest arrives at or after 22:00 on the check-in date (d = true), select **Hechuan Hotel**.  
   - *Supported by H20* (arrival after 22:00 → Hechuan).  
   - *Conflict*: H01 (e AND d → Qinglan), H02 (e AND d → Songting), H04 (e AND d → not Qinglan).  

3. **Condition b**: If the lead guest traveled by train (including high-speed trains, b = true), select **Yunbo Hotel**.  
   - *Supported by H01, H12* (train → Yunbo).  

#### **Default**
If none of the above conditions are true, select **Songting Hotel**.  
- *Supported by H01, H05, H08, H10, H16* (default fallback).  

#### **Unresolved Conflicts**
- **Condition a**: Mapped to **Yunbo Hotel** in some cases (H07, H17), but **Songting Hotel** in others (H11).  
- **Condition d**: Conflicting mappings for combinations with e (H01, H02, H04).  
- **Condition e AND d**: H01 (Qinglan), H02 (Songting), H04 (not Qinglan).  
- **Condition c**: H18 maps c (≥3 nights) to **Hechuan Hotel**, but H19 maps c AND e to **Yunbo Hotel**.  

#### **Instance-Specific Guidance**
- Prioritize **a** > **d** > **b** in evaluation order.  
- Avoid **Qinglan Hotel** unless explicitly required by e AND d (H01).  
- If **a** or **d** is true but the label is incorrect, re-evaluate with **b** or **c**.  
- Default to **Songting Hotel** if all conditions fail.  
```