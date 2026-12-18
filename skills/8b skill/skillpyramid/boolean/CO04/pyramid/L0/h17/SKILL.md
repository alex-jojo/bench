---
name: CO-co04-h17
description: |
  The observations establish that paths containing directories named `generated`, `v2`, or `models` (regardless of depth) are assigned to `@example/sdk-tooling`. This aligns with the example where `generated` and `v2` in the path triggered the correct label. However, this pattern may not cover all edge cases (e.g., nested directories or other directory names), and alternative mappings (e.g., `models` to a different team) remain untested.
---

The observations establish that paths containing directories named `generated`, `v2`, or `models` (regardless of depth) are assigned to `@example/sdk-tooling`. This aligns with the example where `generated` and `v2` in the path triggered the correct label. However, this pattern may not cover all edge cases (e.g., nested directories or other directory names), and alternative mappings (e.g., `models` to a different team) remain untested. 

**Skill**: If a path includes `generated`, `v2`, or `models` in any directory level, assign to `@example/sdk-tooling`.  
**Guidance**: Prioritize condition 3 (c/d/e) over others. Unresolved: Could `models` map to a different team in other contexts.  
**Trajectory ID**: H17
