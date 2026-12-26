---
name: HT-ht06-h08
description: |
  Provisional Skill for Instance H08
---

### Provisional Skill for Instance H08

**Observation:**  
In H08, the lead guest’s first meeting starts at **08:30** (a is **true**), but the submitted label **Songting Hotel** was incorrect. This suggests that **a being true does not map to Songting Hotel** in this instance.  

**Key Facts Established:**  
- **a is true** (meeting starts before 09:00 on the day after check-in).  
- **d is false** (arrival at 20:30 < 22:00 on check-in date).  
- **b is false** (flight is not a train).  
- **c is false** (stay is two nights, not three).  
- **e is false** (lead guest has visited before).  
- **f is true** (at least two travelers).  

**Unresolved Alternatives:**  
- The correct label is **not Songting Hotel** when **a is true** (as per H08).  
- The conditions **d**, **b**, or **c** may map to other labels, but their specific roles are untested in this example.  

**Instance-Specific Guidance:**  
- **Avoid Songting Hotel** when **a is true** (meeting starts before 09:00 on the morning after check-in).  
- Further data is needed to confirm mappings for **d**, **b**, or **c**.  

**Cited Trajectory:**  
- H08: a=true, e=false, f=true, c=false, d=false, b=false → Songting Hotel (incorrect).
