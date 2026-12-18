---
name: CO-co05-h18
description: |
  The observations establish that when a file path includes a directory named `generated`, it is labeled `@example/core`. This aligns with the example provided, where the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` correctly maps to `@example/core`.
---

The observations establish that when a file path includes a directory named `generated`, it is labeled `@example/core`. This aligns with the example provided, where the path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` correctly maps to `@example/core`. 

**Skill:**  
If a directory component in the path is exactly `generated`, the file belongs to `@example/core`. This is supported by the example observation (ID H18), where the presence of `generated` in the directory structure led to the correct label. 

**Unresolved Alternative:**  
While the example suggests `generated` maps to `@example/core`, other paths with `generated` might belong to different teams if additional rules (e.g., deeper nesting or other directory names) apply. However, the current trajectory only confirms this mapping for the given case.
