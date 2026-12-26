

# **Decision Procedure for Hotel Selection**

## **Ordered Conditions & Hotel Mappings**
1. **Condition A (a):**  
   - **Trigger:** First meeting starts strictly before 09:00 on the morning after check-in.  
   - **Hotel:** **Songting Hotel**  
   - **Precedence:** Evaluated first. Overrides other conditions if true.  
   - **Evidence:** Confirmed in H05, H08, H13, H18.  

2. **Condition B (b AND f):**  
   - **Trigger:** Final intercity leg is a train (b = true) **AND** at least two travelers (f = true).  
   - **Hotel:** **Hechuan Hotel**  
   - **Precedence:** Evaluated second if Condition A is false.  
   - **Evidence:** Confirmed in H14, H17, H19.  

3. **Condition C (c AND e AND d):**  
   - **Trigger:** Booking covers ≥3 consecutive nights (c = true), first visit (e = true), and arrival ≥22:00 on check-in date (d = true).  
   - **Hotel:** **Yunbo Hotel**  
   - **Precedence:** Evaluated third if Conditions A and B are false.  
   - **Evidence:** Confirmed in H15.  

## **Default Option**  
- **Hotel:** **Qinglan Hotel**  
- **Trigger:** All three conditions (A, B, C) are false.  
- **Evidence:** Confirmed in H01, H12 (where a, b, c were false).  

---

## **Key Conflicts & Unresolved Alternatives**  
1. **Condition B (b alone):**  
   - **H06** maps **b = true** to **Songting Hotel**, conflicting with H14–H19 (which map **b AND f** to **Hechuan Hotel**).  
   - **Resolution:** Prioritize **b AND f** over **b alone** (as per H14–H19).  

2. **Condition C (c AND e AND d):**  
   - **H07** maps **e AND c** to **Yunbo Hotel**, but **H15** requires **d** to be true.  
   - **Resolution:** Only **c AND e AND d** triggers **Yunbo Hotel** (H15).  

3. **Condition A (a) vs. d (arrival after 22:00):**  
   - **H04** prioritizes **d = true** over **a = true** (even if a meeting starts before 09:00).  
   - **Conflict:** H05, H08, H13, H18 prioritize **a** over **d**.  
   - **Resolution:** **a** takes precedence if true, unless **d** is explicitly prioritized in the ordered conditions (see H04).  

4. **Condition C (c alone):**  
   - **H10** maps **c AND d** to **Hechuan Hotel**, conflicting with **H07** (c AND e → Yunbo).  
   - **Resolution:** **c AND e AND d** is the only validated trigger for **Yunbo Hotel** (H15).  

---

## **Instance-Specific Guidance**  
- **Prioritize Conditions in Order:** A → B → C.  
- **Default to Qinglan Hotel** if all three conditions are false.  
- **Avoid Assumptions:**  
  - **b = true** alone does not trigger **Songting Hotel** (H06 is likely an outlier).  
  - **c = true** alone may not map to a specific hotel (H10 and H16 conflict).  
- **Resolve Conflicts with Feedback:** Use observed feedback to refine mappings (e.g., H18 confirms **a** triggers **Songting**, not Qinglan).  

---

## **Unresolved Alternatives**  
- **Mapping for c = true alone:** No definitive hotel identified.  
- **Default Hotel:** Confirmed as **Qinglan Hotel** in H01 and H12, but H12 rules it out in a specific case.  
- **Role of f (group size):** Only validated in **b AND f** (H14–H19).  

**Supporting Trajectory IDs:** H01, H05, H06, H07, H08, H10, H14–H19, H20.