---
name: multi-select-ol06-r10
description: |
  **Skill:**
---

**Skill:**  
When an employee is moving from another city (`cross_city_move = true`), the required sections include **Appointment (a)**, **Equipment handover (d)**, **Relocation support (e)**, and **Remote access (f)**. The inclusion of **Referral award (x)** is an untested possibility, as the evidence does not explicitly link `cross_city_move` to this section. However, the trajectory confirms that these sections were added and accepted, suggesting the policy may require them under the observed conditions.  

**Observations:**  
- `cross_city_move = true` triggers **a**, **d**, **e**, and **f** (confirmed by the successful submission).  
- `normally_remote = true` necessitates **f** (directly supported by the policy).  
- `company_equipment = false` does not rule out **d**, indicating the policy may prioritize relocation logistics over equipment issuance.  
- **x** is untested, as the policy does not explicitly tie `cross_city_move` to referral awards, but its inclusion aligns with the trajectory’s success.  

**Unresolved Alternative:**  
The policy’s rationale for including **x** remains unclear, as the request did not mention referrals. This could be a coincidental addition or a hidden rule. Further evidence is needed to confirm its necessity.
