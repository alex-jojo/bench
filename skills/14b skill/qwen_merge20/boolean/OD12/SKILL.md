

# Skill for Current Instance

## **Decision Procedure**

Evaluate the following conditions in **order** and apply the **first true condition**. If all three are false, apply the **default**.

---

### **Condition 1**:  
**a AND b AND c** → "Double points"  
- **a** = First order  
- **b** = Membership status is "Member"  
- **c** = Order placed through the app  

**Example**:  
In **H01**, all three facts are true, and the correct label is **"Double points"**.  
**H17** confirms that **a** alone (first order) is sufficient for **"Double points"** if no higher-priority condition applies.

---

### **Condition 2**:  
**b AND c** → "CNY 20 off"  
- **b** = Membership status is "Member"  
- **c** = Order placed through the app  

**Example**:  
**H02**, **H11**, and **H19** confirm that **b AND c** triggers **"CNY 20 off"**.  
**H03** shows that **b AND c AND d** (with **d** true) still applies **"CNY 20 off"** as the first condition.

---

### **Condition 3**:  
**d AND e** → "Free shipping"  
- **d** = Merchandise subtotal ≥ CNY 200  
- **e** = Order includes a store-brand item  

**Example**:  
**H10** and **H15** confirm that **d AND e** triggers **"Free shipping"**.  
**H15** also shows that **c AND d** (App + subtotal ≥ 200) may trigger **"Free shipping"**, but this is not explicitly tested here.

---

### **Default**:  
If all three conditions are false → "No promotion"  

**Example**:  
**H12** confirms that if **a, b, c, d, e, f** are all false, the default applies.

---

## **Unresolved Alternatives**  
- **Condition 1** may include only **a** (first order) without **b** or **c**, but this is not explicitly tested.  
- **Condition 3** might also include **c AND d** (App + subtotal ≥ 200) for **"Free shipping"** (as in **H15**), but this conflicts with **H10**'s **d AND e** mapping.  
- **H05** and **H09** suggest **b AND f** (Member + weekend) might trigger **"Double points"**, but this is not explicitly tested.

---

## **Instance-Specific Guidance**  
1. **Check Condition 1 first**: If **a, b, c** are all true, apply **"Double points"** immediately.  
2. **Check Condition 2 next**: If **b, c** are true, apply **"CNY 20 off"**.  
3. **Check Condition 3 last**: If **d, e** are true, apply **"Free shipping"**.  
4. **Default to "No promotion"** if none of the above apply.  

**Note**: Conflicts exist in the mapping of **"Free shipping"** (e.g., **c AND d** vs. **d AND e**). Use **Condition 3** as defined unless further evidence clarifies the rule.