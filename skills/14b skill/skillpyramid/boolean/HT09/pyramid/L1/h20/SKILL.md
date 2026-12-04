---
name: HT-ht09-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
When condition **d** (arrival at or after 22:00 on check-in date) is true, [reuse skill: evaluate-conditions-select-hotel | when: condition d is true | provides: hotel selection based on condition mapping].  

**Supporting Trajectory**:  
- **H20** confirms this rule: arrival at 23:10 (≥22:00) → **Hechuan Hotel** via condition **d**.  
- Other conditions (**a**, **b**) are false, so **d** is the first true condition in the evaluation sequence.  

**Unresolved Alternatives**:  
- No evidence yet links **d** to other hotels or rules out other conditions (e.g., **c**, **e**, **f**) for this instance.  
- Future cases must test whether **d** consistently maps to **Hechuan Hotel** or if other conditions override it.
