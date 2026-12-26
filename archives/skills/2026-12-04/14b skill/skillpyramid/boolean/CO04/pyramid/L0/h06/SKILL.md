---
name: CO-co04-h06
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
If a file path starts with `sdk/tests/` **and** contains a directory named `generated` or `models` at any depth, assign `@example/sdk-tooling`.  

**Supporting Evidence:**  
- **Trajectory H06** confirms this rule: the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` includes both `generated` and `models` directories, and the correct label was `@example/sdk-tooling`.  

**Unresolved Alternatives:**  
- Other combinations (e.g., `sdk/tests/` + `v2` or `payments`) may also map to `@example/sdk-tooling`, but this hasn’t been tested.  
- The exact role of `v2` or `payments` in this logic remains unexplored.  

**Guidance:**  
Prioritize `@example/sdk-tooling` for paths starting with `sdk/tests/` and containing `generated` or `models`. Default to `@example/quality` if none of the conditions apply.
