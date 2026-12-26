

```markdown
# Button Action Skill for Instance R10

## Application Procedure

1. **Classify the pre-press relationship** of the inspection pair for the pressed button (direct, indirect, or disconnected).
2. **Apply the corresponding rule** for the button based on the relationship.
3. **Target the inspection pair’s track** unless the rule specifies an unrelated track (e.g., K1 removes AE when AB is direct).

---

## Conditional Rules

### **K1 (AB)**
- **If AB is disconnected** (no direct/indirect route):  
  **Add AB** (H01-Step2, H04-3, H05-Step4, H07-Step1, H11-Step2, H14-Step4, H17-Step2, H19-Step5).
- **If AB is direct** (track AB exists):  
  **Remove AE** (H01-Step8, H04-6, H07-Step5, H11-Step7, H17-Step5, H19-Step1).  
  *Exception:* Step H02-Step4 removes AE instead of AB (conflict noted).
- **If AB is indirect** (connected via other stations):  
  **Add AB or BD** (H05-Step1, H18-Step1, H20-Step5).  
  *Unresolved:* Inconsistent edits (e.g., H05-Step1 adds BD, H18-Step1 adds BD; H19-Step5 adds AB).

---

### **K2 (CD)**
- **If CD is direct** (track CD exists):  
  **Remove CD** (H03-Step2, H04-1, H05-Step2, H07-Step1, H11-Step1, H14-Step1, H17-Step2, H19-Step1, H20-Step1).
- **If CD is disconnected** (no track or path):  
  **Add BC** (H04-7, H05-Step3, H07-Step3, H11-Step4, H14-Step4, H17-Step4, H19-Step3, H20-Step4).  
  *Unresolved:* Step H01-Step5 removes DE instead of adding BC (conflict).
- **If CD is indirect** (connected via other stations):  
  **Remove DE** (H05-Step3, H14-Step2, H20-Step2).  
  *Unresolved:* Step H01-Step5 removes DE (conflict with BC rule).

---

### **K3 (BE)**
- **If BE is disconnected** (no track or path):  
  **Add BE** (H01-Step3, H04-4, H05-Step5, H07-Step2, H11-Step3, H14-Step5, H17-Step3, H18-Step4, H19-Step4, H20-Step6).  
  *Exception:* Step H04-2 removes AD instead of adding BE (conflict).
- **If BE is direct** (track BE exists):  
  **Add AC** (H04-5, H05-Step6, H07-Step4, H11-Step6, H14-Step6, H17-Step5, H19-Step4, H20-Step4).  
  *Unresolved:* Step H01-Step4 removes AE instead of adding AC (conflict).
- **If BE is indirect** (connected via other stations):  
  **Add BE** (H05-Step5, H14-Step5, H20-Step6).  
  *Unresolved:* No evidence for indirect → add BE beyond H05-Step5.

---

## Unresolved Cases

1. **K1 (AB):**  
   - Inconsistent edits when AB is indirect (add AB vs. BD).  
   - Step H02-Step4 removes AE instead of AB when AB is direct (conflict).

2. **K2 (CD):**  
   - Step H01-Step5 removes DE instead of adding BC when CD is disconnected (conflict).  
   - Step H04-2 removes AD instead of adding CD when BE is disconnected (conflict).

3. **K3 (BE):**  
   - Step H04-2 removes AD instead of adding BE when BE is disconnected (conflict).  
   - Step H01-Step4 removes AE instead of adding AC when BE is direct (conflict).

4. **General:**  
   - Edits to unrelated tracks (e.g., K1 removes AE, K3 removes AD) are unexplained in most cases.  
   - No rule specifies edits for indirect relationships beyond adding the inspection pair’s track.

---

## Supported Rules Summary

| Button | Relationship | Action | Evidence |
|--------|--------------|--------|----------|
| K1     | Disconnected | Add AB | H01-Step2, H04-3, H07-Step1 |
| K1     | Direct       | Remove AE | H04-6, H07-Step5 |
| K2     | Direct       | Remove CD | H03-Step2, H04-1 |
| K2     | Disconnected | Add BC | H04-7, H07-Step3 |
| K3     | Disconnected | Add BE | H01-Step3, H04-4 |
| K3     | Direct       | Add AC | H04-5, H07-Step4 |

**Note:** Conflicts and unresolved cases are marked explicitly. Apply the most consistent rule unless evidence indicates an exception.
```