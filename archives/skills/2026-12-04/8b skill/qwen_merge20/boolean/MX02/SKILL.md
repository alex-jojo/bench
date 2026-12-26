

To determine the priority of an email, evaluate the following three conditions in order, and apply the first true condition. If none are true, use the default priority **P3**.

### **Priority Conditions**
1. **(a AND b)** → **P0**  
   - *If the email reports a service failure (a) and the customer's business is affected (b), prioritize P0.*  
2. **(c)** → **P2**  
   - *If the email states no workaround is available (c), prioritize P2.*  
3. **(d OR e OR f)** → **P1**  
   - *If the email includes a deadline (d), an executive sender (e), or an urgent request (f), prioritize P1.*  
   - *Note: Urgent requests (f) override the default but do not override P0 or P2 if they are triggered by other conditions.*  

### **Default**  
- **P3** (used only if all three conditions are false).  

---

### **Example Application**  
**Email:**  
- **a = False** (no service failure)  
- **b = False** (customer not affected)  
- **c = True** (no workaround)  
- **d = False** (no deadline)  
- **e = True** (executive sender)  
- **f = False** (no urgent request)  

**Evaluation:**  
1. **(a AND b)** → False  
2. **(c)** → True → **P2**  

**Priority:** **P2**  

---

### **Unresolved Conflicts**  
- **Condition 2 (c)** overrides **Condition 3 (d/e/f)** even if the latter is true.  
- **Executive sender (e)** and **urgent request (f)** may interact with other conditions (e.g., **c**), but the priority hierarchy remains as above.  
- **Deadline (d)** and **customer impact (b)** are critical for **P0** but are secondary to **c** and **e/f**.  

Use this framework to consistently apply the priority rules while resolving ambiguities through the provided examples.