

# Priority Assignment Skill for Email Triage

## **Key Conditions and Priority Mapping**  
Evaluate conditions in **order** and apply the **first true condition**. If all conditions are false, use the **default (P3)**.  

### **Condition 1 (P0):**  
- **(a AND b) OR (e AND c)**  
  - **a (service failure) AND b (business affected)** → P0  
  - **e (executive) AND c (no workaround)** → P0  
  - *Examples: H09, H10, H18, H19*  

### **Condition 2 (P1):**  
- **(a AND b AND ¬c) OR (b AND c) OR (e AND d)**  
  - **a AND b AND ¬c** → P1 (service failure + business impact + workaround exists)  
  - **b AND c** → P1 (business impact + no workaround)  
  - **e AND d** → P1 (executive + deadline)  
  - *Examples: H18, H15, H16, H14*  

### **Condition 3 (P2):**  
- **(d OR f) AND (¬a AND ¬b)**  
  - **d (deadline) OR f (urgent request)** → P2  
  - **Only if service is normal (¬a) AND business is unaffected (¬b)**  
  - *Examples: H01, H04, H12*  

### **Default (P3):**  
- All conditions false → P3  

---

## **Unresolved Conflicts**  
1. **Executive + Urgent Request (e AND f):**  
   - **H13** → P0  
   - **H07, H17** → P2  
   - *Conflict: Rule unclear. Prioritize P2 unless explicit P0 is confirmed.*  

2. **Service Failure (a) Alone:**  
   - **H09** → P0 (a alone)  
   - **H20** → P3 (a true, b false, no other conditions)  
   - *Conflict: Rule ambiguous. Apply P0 only if b is true; otherwise, default to P3.*  

3. **Executive + No Workaround (e AND c):**  
   - **H19** → P0 (even if a and b are false)  
   - *No conflicting evidence; treat as definitive.*  

---

## **Instance-Specific Guidance**  
- **Always check for P0 first** (a AND b or e AND c).  
- **Apply P1** for business impact (b) with or without workaround (c), or executive + deadline (e AND d).  
- **P2** applies to deadlines/urgency (d/f) **only** when service and business are unaffected.  
- **Avoid P0** for a alone (unless b is true).  
- **Resolve conflicts** by prioritizing explicit urgency (f) over deadlines (d) or sender role (e).  

--- 

**Example:**  
- **Email:** "Service failure (a) but no business impact (¬b), deadline (d) stated."  
  - **Condition 3 applies** → **P2**.  
- **Email:** "Executive (e) requests urgent action (f), no deadline (¬d)."  
  - **Conflict between H13 (P0) and H07 (P2)** → **Default to P2**.  
- **Email:** "Service failure (a) and business impact (b), but workaround exists (¬c)."  
  - **Condition 2 applies** → **P1**.