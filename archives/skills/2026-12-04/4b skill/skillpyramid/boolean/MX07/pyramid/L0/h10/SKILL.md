---
name: MX-mx07-h10
description: |
  The email reports that the customer's work is blocked (fact **b**), which directly satisfies condition **b** (customer's business is affected). This triggers the priority **P1**.
---

The email reports that the customer's work is blocked (fact **b**), which directly satisfies condition **b** (customer's business is affected). This triggers the priority **P1**. 

**Skill Induction**:  
The email's content (customer's work blocked) activates condition **b**, leading to **P1**. The absence of a deadline (d), no workaround (c), and non-executive sender (e) do not override this. The correct label is **P1**, not **P3** as submitted.  

**Instance-Specific Guidance**:  
- **b** (customer's business affected) is the key trigger here.  
- **d** (deadline) and **c** (no workaround) are false, so they do not influence the priority.  
- **e** (executive sender) is false, so it does not apply.  
- The default (P3) is invalid because **b** is true.  

**Unresolved Alternative**:  
If the customer's work being blocked were not explicitly stated, the priority might default to **P3** (e.g., if **b** were false but **d** or **c** were true). However, in this case, **b** is confirmed, so **P1** is correct.  

**Markdown Skill**:  
If the customer's business is affected (b), assign **P1**. Otherwise, check for deadlines (d) or workarounds (c), and default to P3 if none apply.
