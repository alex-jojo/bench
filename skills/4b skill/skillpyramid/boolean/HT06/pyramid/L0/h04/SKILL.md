---
name: HT-ht06-h04
description: |
  The example input involves a lead guest traveling alone (f = false), first visit (e = true), arriving by train (b = true), and staying for two nights (c = false). Evaluating the conditions in order:
---

The example input involves a lead guest traveling alone (f = false), first visit (e = true), arriving by train (b = true), and staying for two nights (c = false). Evaluating the conditions in order:  
- **a** (meeting before 09:00) is false.  
- **b** (train arrival) is true, so the hotel is determined by this condition.  

The rule for **b** (train arrival) implies the hotel must align with the lead guest’s intercity leg. Since the stay is two nights (c = false) and arrival is at 20:30 (d = false), the hotel must satisfy **b**’s criteria. The correct hotel is **Yunbo Hotel**, as it is the only option associated with train-based selection.  

**Skill**:  
If the lead guest arrives by **train** (b = true), the hotel is **Yunbo Hotel**.  
**Unresolved Alternative**: If the train’s arrival time or stay duration changes, the selection might vary, but the train-based rule remains valid.  

**Label**: Yunbo Hotel
