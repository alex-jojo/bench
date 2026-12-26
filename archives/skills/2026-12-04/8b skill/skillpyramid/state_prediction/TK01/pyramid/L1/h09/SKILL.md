---
name: state-prediction-tk01-h09
description: |
  Skill: Valve Effects Based on Comparison using shared adjustment logic
---

### Skill: Valve Effects Based on Comparison

**Rules:**
- **V1 (A and B):**
  - [reuse skill: valve-comparison-adjustment | when: V1 opens | provides: level adjustment]
- **V2 (B and C):**
  - [reuse skill: valve-comparison-adjustment | when: V2 opens | provides: level adjustment]
- **V3 (C and D):**
  - [reuse skill: valve-comparison-adjustment | when: V3 opens | provides: level adjustment]

**Applicability:**
- These rules delegate to the standardized adjustment logic in `valve-comparison-adjustment`, ensuring consistent behavior across all valves. Conflicts in steps may indicate data inconsistencies or untested edge cases.

**Unresolved Cases:**
- **V2 (LOW):** No explicit example of B < C was observed, so the rule for LOW (B < C) is inferred but untested.
- **V1 (HIGH):** No explicit example of A > B was observed, so the rule for HIGH (A > B) is inferred but untested.
- **V3 (EQUAL):** Confirmed in the first step, but no other EQUAL cases were tested.

**Observations:**
- The trajectory's steps align with the derived rules in most cases, except for inconsistent changes in tanks not directly connected to the opened valve (e.g., D changing during V2 activation). These anomalies may require further validation or clarification.
