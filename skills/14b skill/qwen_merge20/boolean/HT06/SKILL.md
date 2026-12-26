

# **Decision Procedure for Hotel Selection**

## **Ordered Conditions and Mappings**
Evaluate the following three conditions **in order**. The first **true** condition determines the hotel. If all are false, use the **default** (Qinglan Hotel).

---

### **Condition 1: Early Meeting and First Visit**  
**If** `a` (meeting before 09:00) **AND** `e` (first visit) are **true**, select **Songting Hotel**.  
- **Supporting Evidence**: H03 (a=true, e=true → Songting).  
- **Conflict Note**: H04 (e=true, b=true) rules out Songting, but this condition only applies when `a` and `e` are both true.

---

### **Condition 2: First Visit and 3 Consecutive Nights**  
**If** `e` (first visit) **AND** `c` (≥3 nights) are **true**, select **Hechuan Hotel**.  
- **Supporting Evidence**: H07, H14 (e=true, c=true → Hechuan).  
- **Conflict Note**: H15 (e=true, b=true) maps to Qinglan, but this condition only applies when `e` and `c` are true.

---

### **Condition 3: Late Arrival and Train**  
**If** `d` (arrival ≥22:00) **AND** `b` (train as final leg) are **true**, select **Yunbo Hotel**.  
- **Supporting Evidence**: H11 (d=true, b=true → Yunbo).  
- **Conflict Note**: H10 (d=true alone) maps to Qinglan, but this condition requires both `d` and `b` to be true.

---

### **Default (All Conditions False)**  
If **none** of the above conditions are met, select **Qinglan Hotel**.  
- **Supporting Evidence**: H06 (e=true, d=true, f=true, a=false, b=false, c=false → default not Yunbo).  
- **Unresolved**: Exact default mapping is inferred from elimination; further data may refine this.

---

## **Instance-Specific Guidance**
- **Prioritize** `a` and `e` first (Songting).  
- **Next**, check `e` and `c` (Hechuan).  
- **Finally**, evaluate `d` and `b` (Yunbo).  
- **Avoid** assuming `b` alone maps to Qinglan (H17) unless `d` is also true (H11).  
- **Unresolved**: The role of `f` (group size) and `c` (nights) in non-first-visit cases remains untested.  

## **Unresolved Alternatives**
- **Condition Order Ambiguity**: The exact precedence of conditions like `a` vs. `d` is not fully resolved.  
- **Default Hotel**: While Qinglan is used by default, this may not be explicitly confirmed in all cases.  
- **Train Arrival (b)**: Conflicts exist between `b` alone (Qinglan) and `b` with `d` (Yunbo). Further data is needed to clarify.  

---

**Example**:  
- If `a=true` (early meeting) and `e=true` (first visit), **Songting Hotel** is selected.  
- If `e=true` (first visit) and `c=true` (3 nights), **Hechuan Hotel** is selected.  
- If `d=true` (late arrival) and `b=true` (train), **Yunbo Hotel** is selected.  
- If all are false, **Qinglan Hotel** is the default.