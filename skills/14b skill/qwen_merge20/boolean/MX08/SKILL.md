

# Merged Priority Decision Procedure

## **Priority Conditions (Evaluated in Order of Precedence)**

1. **P0 (Highest Urgency):**  
   - **(a AND b AND c)**: Service failure, business impact, and no workaround.  
     *(Supported by H07, H14, H20)*  
   - **(a AND c)**: Service failure and no workaround, even without business impact.  
     *(Supported by H15, but conflicts with H07/H14 which require all three factors)*  

2. **P1 (High Urgency):**  
   - **(c AND d)**: No workaround and a stated deadline.  
     *(Supported by H16)*  
   - **(b AND c)**: Business impact and no workaround.  
     *(Supported by H18)*  
   - **(d AND e)**: Deadline and executive sender.  
     *(Supported by H12, but conflicts with H09 which maps this to P1)*  

3. **P2 (Medium Urgency):**  
   - **(b AND f AND ¬c)**: Business impact, urgent request, and workaround available.  
     *(Supported by H19)*  
   - **(e AND f)**: Executive sender and urgent request.  
     *(Supported by H17, but conflicts with H10 which defaults to P3 without other conditions)*  
   - **(d AND f)**: Deadline and urgent request.  
     *(Supported by H04)*  

4. **P3 (Default):**  
   - If none of the above conditions are met.  

---

## **Unresolved Conflicts and Guidance**  
- **(a AND c) → P0 vs. (a AND b AND c) → P0**:  
  - H15 prioritizes **(a AND c)** alone for P0, but H07/H14 require **(a AND b AND c)**.  
  - **Guidance**: If **(a AND c)** is true, prioritize **P0** unless **b** is explicitly false (e.g., business unaffected).  

- **(d AND e) → P0 vs. (d AND e) → P1**:  
  - H12 maps **(d AND e)** to **P0**, while H09 maps it to **P1**.  
  - **Guidance**: If **(d AND e)** is true, check if **a, b, c** are also true. If not, default to **P1**.  

- **(e AND f) → P2 vs. (e) → P3**:  
  - H17 maps **(e AND f)** to **P2**, but H10 states **e alone** defaults to **P3**.  
  - **Guidance**: **(e AND f)** triggers **P2**, while **e alone** (without urgency or other factors) defaults to **P3**.  

- **(c AND d) → P1 vs. (b AND c) → P1**:  
  - Both combinations map to **P1**, but **(b AND c)** is more critical (business impact).  
  - **Guidance**: If **(b AND c)** is true, prioritize **P1** over **(c AND d)** unless **d** is imminent.  

---

## **Instance-Specific Examples**  
- **Case 1**:  
  - **a = true, b = true, c = true** → **P0** (H07/H14).  
- **Case 2**:  
  - **a = true, c = true, b = false** → **P0** (H15) **or** **P1** (H16/H18 if deadline is present).  
- **Case 3**:  
  - **d = true, e = true** → **P0** (H12) **or** **P1** (H09) if **a, b, c** are false.  

---

## **Final Note**  
Always evaluate conditions **in order of precedence**. Conflicting rules (e.g., **(a AND c)** vs. **(a AND b AND c)**) should be resolved by explicitly checking for **b** when **(a AND c)** is true.