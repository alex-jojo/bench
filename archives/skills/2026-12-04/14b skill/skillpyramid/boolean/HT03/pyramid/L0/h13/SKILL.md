---
name: HT-ht03-h13
description: |
  **Skill for Instance H13**
---

**Skill for Instance H13**  
If the lead guest's final intercity leg is a train (condition **b** is true), select **Yunbo Hotel**.  

**Observations from H13**:  
- The lead guest traveled via a **high-speed train** (a train), satisfying **b = true**.  
- Other conditions (**a**, **c**, **d**, **e**) were false (e.g., meeting after 09:00, only one night, arrival before 22:00, prior visit).  
- **Yunbo Hotel** was correctly selected, linking **b = true** to this label.  

**Unresolved Alternatives**:  
- No evidence rules out other conditions (e.g., **d** or **f**) mapping to other hotels.  
- The default option remains untested in this case.  

**Future Guidance**:  
Prioritize **b = true** (train as final leg) to select **Yunbo Hotel**. If **b** is false, evaluate other conditions or use the default.
