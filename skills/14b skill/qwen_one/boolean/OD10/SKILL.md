

### Skill for Promotion Application

**Rule:**  
If the customer is a **Member** (`b`), the merchandise subtotal is **at least CNY 200** (`d`), and the order includes a **store-brand item** (`e`), then apply **"CNY 20 off"**.  
Otherwise, check if the order was placed on **Saturday or Sunday** (`f`) **via the App** (`c`): if true, apply **"Double points"**.  
If neither applies, check if the order was placed **via the App** (`c`) and subtotal is **at least CNY 200** (`d`): if true, apply **"Free shipping"**.  
If none of the above, apply **"No promotion"**.

---

### Supporting Trajectories  
- **H03**, **H16**: `b`, `d`, `e` → "CNY 20 off" (correct).  
- **H12**: `b`, `d` false → "No promotion" (incorrect submission).  
- **H05**, **H17**: `f` and `c` true but `b` false → "Double points" (incorrect).  
- **H13**, **H19**: `c` and `d` true but `e` false → "Free shipping" (incorrect).  

---

### Unresolved Alternatives  
- **H14** (and similar cases) suggest a potential conflict: `b`, `d`, `e`, `f` true but "CNY 20 off" was submitted incorrectly. This may indicate an **additional condition** (e.g., `c` must be false or `f` must be false) or a **priority override** in the promotion logic.  
- **H12** implies that `b` alone (without `d` or `e`) does not trigger "Double points", but this remains unconfirmed.  

---

### Guidance for Future Cases  
- Prioritize `b`, `d`, `e` for "CNY 20 off" unless conflicting data emerges.  
- Verify `f` and `c` for "Double points" **only if** `b`, `d`, `e` are false.  
- Use `c` and `d` for "Free shipping" **only if** higher-priority conditions are unmet.  
- Document anomalies (e.g., **H14**) for further analysis.