---
name: CO-co08-h05
description: |
  The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is determined by checking the conditions in order. The path contains a directory component `generated`, satisfying **condition c**. Since no higher-priority conditions (a or b) are met, the team is assigned based on condition c.
---

The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is determined by checking the conditions in order. The path contains a directory component `generated`, satisfying **condition c**. Since no higher-priority conditions (a or b) are met, the team is assigned based on condition c. 

**Skill Induction:**  
If a file path contains a directory component named `generated`, the team is `@example/sdk-tooling`. This conclusion is based on the example where the path included `generated` and the correct label was `@example/sdk-tooling`. Other conditions (e.g., `payments`, `tests`, or `v2`) would override this if met.  

**Unresolved Alternatives:**  
- If `generated` appears in multiple directories (e.g., `generated/models/`), the team remains `@example/sdk-tooling`.  
- If the path also satisfies `payments` (e.g., `sdk/src/payments/`), condition a would take precedence.  

**Instance-Specific Guidance:**  
Check for `generated` in any directory depth. If present and no higher-priority conditions apply, assign `@example/sdk-tooling`.
