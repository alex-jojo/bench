

# Merged Priority Assignment Skill

## **Decision Procedure**  
Evaluate the following ordered conditions in sequence. If none apply, default to **P3**.  

### **Condition 1 (P0):**  
If **any of the following** are true:  
- **a (service failure)** AND **b (customer impact)**  
- **a (service failure)** AND **d (deadline)**  
- **c (no workaround)** alone  
- **e (executive sender)** alone  
→ **Assign P0**  

### **Condition 2 (P1):**  
If **any of the following** are true:  
- **b (customer impact)** AND **c (no workaround)** AND **d (deadline)**  
- **b (customer impact)** AND **d (deadline)**  
- **d (deadline)** AND **e (executive sender)**  
- **c (no workaround)** AND **d (deadline)** AND **f (urgent request)**  
- **b (customer impact)** AND **d (deadline)** AND **f (urgent request)**  
→ **Assign P1**  

### **Condition 3 (P2):**  
If **any of the following** are true:  
- **f (urgent request)** alone  
- **d (deadline)** alone  
- **e (executive sender)** AND **f (urgent request)**  
→ **Assign P2**  

---

## **Instance-Specific Guidance**  
1. **Executive sender (e)** alone triggers **P0**, overriding other conditions (e.g., H01, H09).  
2. **Service failure (a)** with **customer impact (b)** or **deadline (d)** triggers **P0** (H14, H05).  
3. **No workaround (c)** alone triggers **P0** (H19), but **c + d + f** triggers **P1** (H10).  
4. **Deadline (d)** alone triggers **P2** (H13, H17), but **d + b** triggers **P1** (H15).  
5. **Urgent request (f)** alone or with **e** triggers **P2** (H04, H03).  

---

## **Unresolved Conflicts**  
1. **b + c + d** → **P0** (H08) vs. **P1** (H02).  
2. **e + f** → **P2** (H03) vs. **P0** (H09 if b and d are false).  
3. **d** alone → **P2** (H13) vs. **P1** (H12 if e is true).  
4. **c** alone → **P0** (H19) vs. **P1** (H10 if d and f are true).  

---

## **Default (P3)**  
Apply **P3** if **none** of the above conditions are met (e.g., H16).  

--- 

**Note:** Conflicts arise when overlapping facts (e.g., e, d, b) trigger multiple conditions. Use the **earliest true condition** in the hierarchy (Condition 1 > 2 > 3) to resolve ambiguity.