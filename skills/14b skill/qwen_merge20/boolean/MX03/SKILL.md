

# Merged Priority Decision Procedure

## **Ordered Conditions & Priority Mapping**
1. **Condition 1 (P0):**  
   - **a (service failure) AND b (business impact) AND c (no workaround)**  
   - **OR**  
   - **a (service failure) AND f (explicit urgency)**  
   - **OR**  
   - **e (executive sender) AND f (explicit urgency)**  
   - **OR**  
   - **a (service failure) AND c (no workaround)**  

   *→ Priority: P0*  
   *Reason:* Service failure + business impact/no workaround (H08, H11, H16). Executive + urgency (H12, H19). Service failure + no workaround (H11).  

---

2. **Condition 2 (P1):**  
   - **c (no workaround) AND d (deadline)**  
   - **OR**  
   - **d (deadline) AND (e (executive) OR f (explicit urgency))**  

   *→ Priority: P1*  
   *Reason:* Deadline + no workaround (H14, H18). Deadline + executive/urgency (H06, H17).  

---

3. **Condition 3 (P2):**  
   - **e (executive sender) OR f (explicit urgency)**  
   - *Only if Condition 1 and 2 are false*  

   *→ Priority: P2*  
   *Reason:* Executive/urgency without higher urgency triggers (H01, H09, H18).  

---

## **Default Priority (P3):**  
- If none of the above conditions are met.  
- *Example:* No service failure, no deadline, no urgency, and non-executive sender (H04, H15).  

---

## **Key Conflicts & Exceptions**
- **H08 vs. H13:**  
  - **a, b, c** → P0 (H08) vs. **a, b, c, d** → P2 (H13).  
  - *Resolution:* If **a, b, c** are true, **P0** applies. If **d** is also true, it may override (H13). Further data needed.  

- **H11 vs. H18:**  
  - **a, c** → P0 (H11) vs. **a, c** (no b) → P3 (H18).  
  - *Resolution:* **a, c** alone may trigger **P0** (H11), but H18’s structure (a AND b) is ambiguous.  

- **H01 vs. H18:**  
  - **e AND f** → P1 (H01) vs. **e OR f** → P2 (H18).  
  - *Resolution:* Executive + urgency may trigger **P0** (H12, H19) or **P1** (H01) depending on other factors.  

---

## **Instance-Specific Guidance**
- **Prioritize Condition 1 first:** Service failure + business impact/no workaround → **P0**.  
- **If Condition 1 fails:** Check **deadline + workaround** or **deadline + executive/urgency** → **P1**.  
- **If Condition 2 fails:** Check **executive/urgency** → **P2**.  
- **Default to P3** if no conditions apply.  

**Note:** Conflicts in condition precedence (e.g., H13, H11) require additional validation. Use this rule as a provisional framework.