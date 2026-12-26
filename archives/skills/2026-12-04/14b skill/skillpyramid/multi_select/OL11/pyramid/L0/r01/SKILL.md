---
name: multi-select-ol11-r01
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Include the access slot section (section c) when `normally_remote` is true.**

#### Observations:  
- In trajectory **R01**, `normally_remote` was **true**, and the reference included an `access_slot` value. However, the draft omitted this section, contributing to the **task_success = false**.  
- The draft included sections **a**, **b**, and **e** (position/start date, contact info, relocation details), but **no section for access slot** (section c). This omission likely caused the failure, as the policy requires sections based on attributes like `normally_remote`.  

#### Inclusion vs. Exclusion:  
- **Included**: Sections **a**, **b**, and **e** were correctly appended with accurate fields (rewarded steps).  
- **Excluded**: Section **c** (access slot) was missing despite `normally_remote = true`. This suggests it is **required** under this condition.  
- **Unresolved**: Whether other sections (e.g., benefits, training) are required in this case remains untested, as the draft did not attempt them.  

#### Unresolved Alternatives:  
- The failure might also stem from missing sections related to **relocation support** (though section **e** was included) or **benefits** (`benefit_name` in reference). However, the **access slot omission** is the most directly supported by the evidence.  

#### Policy Implication:  
This case establishes that `normally_remote = true` **requires** the access slot section. Other conditions (e.g., `cross_city_move`, `support_requested`) do not override this rule here. Further data is needed to confirm if this rule holds universally.
