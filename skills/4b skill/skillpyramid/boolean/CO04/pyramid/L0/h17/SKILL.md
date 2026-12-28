---
name: CO-co04-h17
description: |
  The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by the presence of the `generated` directory component (condition c). This satisfies the third condition, mapping to the label `@example/sdk-tooling`.
---

The correct team for the file path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` is determined by the presence of the `generated` directory component (condition c). This satisfies the third condition, mapping to the label `@example/sdk-tooling`. 

**Skill:**  
If a file path contains a directory named `generated` at any depth, the team is `@example/sdk-tooling`. This is confirmed by the example where the path includes `generated`, and the correct label was `@example/sdk-tooling`. Other possibilities (e.g., `payments`, `quality`, `core`) are ruled out by the absence of conditions a, b, or the default. 

**Unresolved Alternatives:**  
- The presence of `v2` (condition d) or `models` (condition e) does not override condition c in this case.  
- The filename ending in `.py` (condition f) does not influence the team selection here.  

**Guidance:**  
Always check for `generated` in the path first. If present, assign `@example/sdk-tooling`. If not, evaluate other conditions in order.
