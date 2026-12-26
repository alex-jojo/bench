---
name: CO-co06-h05
description: |
  Skill Induction
---

### Skill Induction

**Observation**: For the path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`, the correct label was `@example/payments` despite the directory after `sdk/src/` being `orders` (not `payments`). The path includes `v2` (fact **d**) and ends with `.py` (fact **f**). 

**Rule Established**:  
If a path contains `v2` **and** ends with `.py` (i.e., **d AND f**), it maps to `@example/payments`. This overrides the default and other conditions (e.g., **a**, **b**, or **c**). 

**Unresolved Alternatives**:  
- The rule might also apply if the path contains `models` (fact **e**) and ends with `.py`.  
- The presence of `generated` (fact **c**) might override this rule in other cases, but no data supports that yet.  

**Instance-Specific Guidance**:  
Prioritize **d AND f** over other conditions when determining ownership. If a path includes `v2` and ends with `.py`, label it `@example/payments` unless another condition explicitly takes precedence.  

**Supporting Trajectory ID**: H05.
