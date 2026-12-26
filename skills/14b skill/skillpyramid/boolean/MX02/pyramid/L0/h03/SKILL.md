---
name: MX-mx02-h03
description: |
  **Skill Induction:**
---

**Skill Induction:**  
When a service failure (a) is reported and the customer's business is unaffected (¬b), the priority is **P1**. This is supported by trajectory H03, where a service failure (a) was present but the customer's business was unaffected (b false), resulting in a correct P1 classification. The presence of an executive sender (e) alone does not override this unless combined with an urgent request (f), which was absent here.  

**Unresolved Alternatives:**  
- The role of deadlines (d) and workarounds (c) in overriding service failure (a) remains untested in this case.  
- Whether a service failure (a) with an executive sender (e) but no urgent request (f) consistently results in P1 is confirmed here, but broader edge cases (e.g., a + d) require further validation.  

**Instance-Specific Guidance:**  
- Prioritize **P1** for service failures (a) when the customer's business is unaffected (¬b).  
- Reserve **P0** for cases where a service failure (a) **and** business impact (b) are both present.  
- **P2** requires explicit urgent requests (f) or executive involvement (e) without conflicting factors.
