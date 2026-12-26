---
name: multi-select-ol08-r05
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
- **Equipment handover (d)** is required when `company_equipment` is true (equipment issued).  
- **Remote access (f)** is required when `normally_remote` is true (employee works remotely).  

**Observations from Trajectory (R05):**  
- The draft included `d` (rewarded) and excluded `f` (untested).  
- The submission failed, indicating `f` was missing despite being required by `normally_remote = true`.  
- Sections `a`, `b`, `x`, and `y` were added but not rewarded, suggesting they are not required under the policy.  

**Untested Possibility:**  
- Whether `f` (remote access) is required for remote employees. The evidence rules out unneeded sections like `a`/`b`/`x`/`y`, but `f` was omitted in the example, leading to task failure.  

**Alternative Explanations:**  
- The policy might require `f` only if `normally_remote` is true, which it is. No evidence supports excluding `f` in this case.  

**Actionable Rule:**  
Always include `d` (equipment handover) when `company_equipment` is true and `f` (remote access) when `normally_remote` is true. Exclude untested sections like `a`/`b`/`x`/`y` unless policy explicitly mandates them.  

**Cited Trajectory:**  
- Step 3: Adding `c` (training schedule) yielded 0 reward, ruling out its necessity.  
- Step 4: Adding `d` (equipment handover) was rewarded, confirming its requirement.  
- Outcome: Task failure due to missing `f` (remote access).
