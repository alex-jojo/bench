

# Email Priority Decision Procedure

## **Ordered Conditions & Priority Mapping**
1. **Condition 1: Executive sender (e)**  
   - **If true** → **P0** (highest priority)  
   - *Unresolved*: Could e be overridden by other factors (e.g., no deadline, no urgency)?  
   - *Source*: H01, H06, H17  

2. **Condition 2: Urgent request (f)**  
   - **If true** → **P0**  
   - *Unresolved*: Does f always override deadlines (d) or workarounds (c)?  
   - *Source*: H06, H10, H17  

3. **Condition 3: Service failure (a) AND business impact (b) AND no workaround (c)**  
   - **If true** → **P0**  
   - *Unresolved*: Conflicting examples (H13 vs. H18) suggest this may not always trigger P0.  
   - *Source*: H12, H18  

## **Default Priority (if all conditions false)**  
- **P3**  

---

## **Key Exceptions & Conflicts**
### **1. Executive (e) vs. Urgent Request (f)**  
- **H01**: e → P0 (even without urgency, deadline, or service failure).  
- **H17**: e + f → P1 **unless** a, b, c are true.  
- **Conflict**: H01 and H17 contradict on whether e + f triggers P0 or P1.  

### **2. Service Failure (a) + Business Impact (b) + No Workaround (c)**  
- **H18**: a + b + c → P0  
- **H13**: a + b + c + e + f + ¬d → P3  
- **Conflict**: Presence of e and f may negate P0 in some cases.  

### **3. Deadline (d) vs. Urgent Request (f)**  
- **H10**: f → P0 (overrides d).  
- **H04**: d alone → P3 (without e or f).  
- **H19**: d + ¬e + ¬f → P2  
- **Conflict**: Deadline's impact depends on e/f context.  

### **4. Business Impact (b) + No Workaround (¬c)**  
- **H09**: b + ¬c → P0  
- **H12**: b + ¬c → P0 (even with e or d)  
- **H14**: a + b + c (workaround exists) + d → P1  
- **Conflict**: Presence of a workaround (c) may reduce priority despite b and d.  

---

## **Instance-Specific Guidance**
- **Always prioritize P0** if **e** or **f** is true (unless explicitly overridden by other conditions).  
- **P0** also applies to **a + b + c** (service failure, business impact, no workaround).  
- **P1** is reserved for **d + b** or **e + f** (without higher conditions).  
- **P2** applies to **d + ¬e + ¬f** (H19) or **e + d** (H05).  
- **P3** is the default unless higher conditions are met.  

---

## **Unresolved Alternatives**
- Does **e + f** override **a + b + c**?  
- Can **d** alone justify **P1** without e or f?  
- Is **b + ¬c** sufficient for **P0** even without a?  
- Does **c** (workaround) ever elevate priority (e.g., P1) despite a or b?  

> *Note: Conflicts between sources require further validation. This procedure prioritizes explicit urgency (e/f) and critical failure conditions (a + b + c) as highest priority.*