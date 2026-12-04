---
name: CO-co08-h05
description: |
  Skill for Future Cases
---

### Skill for Future Cases

If a file path contains the directory component `generated` **and** ends with `.py`, assign it to **@example/sdk-tooling**.  

**Supporting Evidence**:  
- Trajectory H05: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` includes `generated` (satisfies **c**) and ends with `.py` (satisfies **f**). The correct label was **@example/sdk-tooling**, confirming this rule.  

**Unresolved Alternatives**:  
- Other combinations of `generated` + non-Python files, or `v2`/`models` directories, may require further testing.  
- No evidence yet links `generated` + `.py` to other teams (e.g., quality or core).  

**Instance-Specific Guidance**:  
Prioritize the **c AND f** condition over others when evaluating paths. If unresolved, default to **@example/sdk-tooling** for generated Python files.
