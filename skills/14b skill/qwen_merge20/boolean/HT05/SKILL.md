

# **Decision Procedure for Hotel Selection**

## **Priority Condition Order**  
Evaluate conditions in this sequence:  
1. **a** (early meeting before 09:00)  
2. **b** (train as final intercity leg)  
3. **c** (≥3 consecutive nights)  
4. **d** (arrival ≥22:00 on check-in date)  
5. **e** (first visit to city)  
6. **f** (≥2 travelers)  
7. **Default** (Songting Hotel)  

---

## **Condition-to-Hotel Mapping**  
### **1. a (Meeting before 09:00)**  
- **Hotel:** **Yunbo Hotel** (H17, H18)  
- **Exception:** If **d** (arrival ≥22:00) is also true, **d** takes precedence (H06).  

### **2. b (Train as final intercity leg)**  
- **Hotel:** **Hechuan Hotel** (H14, H19)  
- **Exception:** If **c** (≥3 nights) is also true, **b AND c** → **Hechuan Hotel** (H05).  
- **Conflict:** Some sources (H12, H13) map **b** to **Yunbo Hotel** or **Qinglan Hotel**; **Hechuan Hotel** is prioritized here due to H14 and H19.  

### **3. c (≥3 consecutive nights)**  
- **Hotel:** **Hechuan Hotel** (H05)  
- **Exception:** If **b** is also true, **b AND c** → **Hechuan Hotel** (H05).  
- **Conflict:** H10 suggests **c AND d** might map to **Hechuan Hotel** or **Yunbo Hotel**; **Hechuan Hotel** is prioritized here.  

### **4. d (Arrival ≥22:00)**  
- **Hotel:** **Songting Hotel** (H04)  
- **Exception:** If **e** (first visit) is also true, **d AND e** → **Hechuan Hotel** (H07).  

### **5. e (First visit)**  
- **Hotel:** **Hechuan Hotel** (H14, H19)  
- **Exception:** If **d** is also true, **d AND e** → **Hechuan Hotel** (H07).  

### **6. f (≥2 travelers)**  
- **Hotel:** Not explicitly mapped in sources; **default** applies if all prior conditions are false.  

### **7. Default**  
- **Hotel:** **Songting Hotel** (H04, H10)  

---

## **Unresolved Conflicts**  
1. **a** maps to **Yunbo Hotel** (H17, H18) but could also map to **Hechuan Hotel** (H11).  
2. **b** maps to **Hechuan Hotel** (H14, H19) but conflicts with **Yunbo Hotel** (H12, H13).  
3. **c** maps to **Hechuan Hotel** (H05) but could conflict with **Yunbo Hotel** (H10).  
4. **d** maps to **Songting Hotel** (H04) but **d AND e** → **Hechuan Hotel** (H07).  

---

## **Instance-Specific Guidance**  
- **Prioritize a > b > c > d > e > f** in evaluation order.  
- **Avoid Qinglan Hotel** unless **a** is explicitly mapped to it (conflicting sources prevent confirmation).  
- **Default to Songting Hotel** only if all conditions are false.  

**Final Rule:**  
> If **a** is true, select **Yunbo Hotel**.  
> If **b** is true, select **Hechuan Hotel**.  
> If **c** is true, select **Hechuan Hotel**.  
> If **d** is true and **e** is true, select **Hechuan Hotel**.  
> Else, select **Songting Hotel**.