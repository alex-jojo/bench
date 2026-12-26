---
name: multi-select-ol06-r12
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Supported Rules:**
- **Sections `a` and `b` are always required.**  
  These sections (position/start date and contact info) were included in this successful task and align with standard onboarding requirements, regardless of attribute flags.

- **Section `e` (relocation contact/deadline) is required when `cross_city_move` is true.**  
  In this case, `cross_city_move` was true, and section `e` was included. This matches the observed pattern. No conflicting evidence exists for this rule.

**Unresolved Alternatives:**
- **Section `f` (access slot) inclusion is not definitively tied to a specific attribute.**  
  While `cross_city_move` was true in this case, and section `f` was included, the policy does not clarify whether this is a direct dependency. Other factors (e.g., `normally_remote` being true) may also play a role, but this remains untested due to limited data.

**Excluded Possibilities:**
- **Sections not listed in the draft (e.g., `c`, `d`, `g`, etc.) are not required here.**  
  The task success confirms that only sections `a`, `b`, `e`, and `f` were correct. Other sections were omitted, and no evidence suggests they should have been included under these conditions.

**Caveat:**  
A single example cannot establish universal rules. For instance, while `cross_city_move` → `section e` is supported here, further testing is needed to confirm it applies broadly. Similarly, the role of `normally_remote` in triggering `section f` remains untested.
