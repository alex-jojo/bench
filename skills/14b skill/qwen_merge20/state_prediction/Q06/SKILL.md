

```markdown
# Key Press Rearrangement Rules for Instance Q06

## Application Procedure

1. **Before each key press**, determine the branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT) for the inspected color's two cards:
   - **BOTH_LEFT**: Both cards are in positions 1–3.
   - **BOTH_RIGHT**: Both cards are in positions 4–6.
   - **SPLIT**: One card in 1–3, one in 4–6.

2. **Apply the corresponding rule** for the selected key and branch:
   - Use the supported rules below.
   - **Unresolved cases** (see below) should be avoided unless further evidence confirms them.

---

## Supported Rules

### **K1 (Inspects G - Green)**
- **SPLIT**: Swap positions **4 ↔ 6**.  
  *Evidence:* H06, H07, H13, H17, H18, H19, H20.  
- **BOTH_LEFT**: No confirmed rule.  
- **BOTH_RIGHT**: No confirmed rule.  

### **K2 (Inspects B - Blue)**
- **SPLIT**: No confirmed rule.  
- **BOTH_LEFT**: No confirmed rule.  
- **BOTH_RIGHT**: No confirmed rule.  

### **K3 (Inspects R - Red)**
- **SPLIT**: No confirmed rule.  
- **BOTH_LEFT**: Swap positions **1 ↔ 5**.  
  *Evidence:* H03, H09, H17, H20.  
- **BOTH_RIGHT**: No confirmed rule.  

---

## Unresolved Cases

### **K1 (G)**
- **BOTH_LEFT**: No evidence.  
- **BOTH_RIGHT**: Conflicting rules (e.g., H01: rotate first 3, H19: swap 1 ↔ 3).  

### **K2 (B)**
- **SPLIT**: Conflicting rules (e.g., H06: rotate left once, H11: swap 1 ↔ 2).  
- **BOTH_LEFT**: Conflicting rules (e.g., H01: rotate first 4, H20: swap 1 ↔ 4).  
- **BOTH_RIGHT**: Conflicting rules (e.g., H06: swap 2 ↔ 6, H10: [1,6,3,4,5,2]).  

### **K3 (R)**
- **SPLIT**: Conflicting rules (e.g., H06: move left R to 4, H18: move right R to front).  
- **BOTH_LEFT**: Conflicting rules (e.g., H15: move to 3 ↔ 5, H16: move to end of left).  
- **BOTH_RIGHT**: Conflicting rules (e.g., H05: rotate 4–6, H10: swap 5 ↔ 6).  

---

## Notes
- **Terminal reward** in multiple trajectories confirms that supported rules (e.g., K1 SPLIT, K3 BOTH_LEFT) are valid for their respective branches.  
- **Unresolved cases** should be tested in future attempts to determine definitive rules.  
- **Avoid assumptions** for unconfirmed branches (e.g., K1/BOTH_LEFT) until further evidence is available.  
```