---
name: state-prediction-tk12-h16
description: |
  Predicts tank levels after opening V1 using shared comparison adjustment logic
---

### Skill: Valve V1 Behavior in Instance H16

**Rules:**  
When **V1** is opened:  
- [reuse skill: adjust-left-tank-by-comparison | when: V1 is opened | provides: left tank adjustment based on A-B comparison]  
- **Tank B** remains unchanged.  
- **Tanks C and D** are not modified by this action.  

**Applicability:**  
This rule applies to all instances where **V1** is opened in this instance, based on the observed trajectory **H16**.  

**Unresolved Cases:**  
- The logic for **Tanks C and D** changes (e.g., why they depend on A/B comparison) is not explicitly defined in the public context. This rule is derived solely from the given trajectory and may not generalize to other scenarios.  

**Evidence:**  
- **Trajectory H16** demonstrates consistent changes when V1 is opened:  
  - **HIGH** (A > B): A-1, B+0.  
  - **EQUAL** (A = B): A+0, B+0.  
  - **LOW** (A < B): A+1, B+0.  

**Limitations:**  
- This skill is specific to the observed behavior in **H16** and does not account for potential variations in other instances.  
- The mechanism linking A/B comparison to C/D changes remains unexplained by the public context.
