

# Gift Box Packing Skill for GB03

---

## **Applicability Rules**

### **Required Items**
- **`a` (Tea)**:  
  - **Always required** (rewarded in all observed successful attempts).  
  - **Uncertainty**: May depend on `first_order` or `member` in untested cases.  

- **`b` (Cookies)**:  
  - **Always required** (rewarded in all observed successful attempts).  
  - **Uncertainty**: May depend on `first_order` or `member` in untested cases.  

- **`c` (Birthday card)**:  
  - **Required if `birthday` is true** (observed in R03, R13, R17).  
  - **Excluded if `birthday` is false** (observed in R01, R06, R17).  

- **`e` (Decorative ribbon)**:  
  - **Required if `gift_wrap` is true** (observed in R03, R12, R13).  
  - **Excluded if `gift_wrap` is false** (observed in R01, R06, R17).  

- **`f` (Extra cushioning pad)**:  
  - **Required if `courier` is true** (observed in R04, R06, R17).  
  - **Uncertainty**: May depend on `gift_wrap` or other attributes in untested cases.  

### **Unneeded Items**
- **`d` (Tasting sample)**:  
  - **Unneeded in most cases** (rewarded 0 in R01, R06, R17).  
  - **Possibly required if `first_order` is true** (observed in R09, R10, R13).  

- **`x` (Brand sticker)**:  
  - **Unneeded if `gift_wrap` is false and `courier` is false** (observed in R15, R17).  
  - **Uncertainty**: May be required if `member` is true (untested).  

- **`y` (Coaster)**:  
  - **Unneeded if `gift_wrap` is true** (observed in R09, R17).  
  - **Uncertainty**: May be required if `first_order` is true (untested).  

- **`x` (Brand sticker)**:  
  - **Unneeded in most cases** (rewarded 0 in R01, R15, R17).  
  - **Uncertainty**: May be required if `member` is true (untested).  

---

## **Packing Procedure**

1. **Check Order Attributes**:  
   - Confirm `birthday`, `gift_wrap`, `courier`, `first_order`, and `member` values from the order slip.  

2. **Pack Required Items**:  
   - Always include `a` (Tea) and `b` (Cookies).  
   - Include `c` (Birthday card) **if `birthday` is true**.  
   - Include `e` (Decorative ribbon) **if `gift_wrap` is true**.  
   - Include `f` (Extra cushioning pad) **if `courier` is true**.  
   - Include `d` (Tasting sample) **if `first_order` is true** (tentative, pending validation).  

3. **Exclude Unneeded Items**:  
   - Exclude `c` (Birthday card) **if `birthday` is false**.  
   - Exclude `e` (Decorative ribbon) **if `gift_wrap` is false**.  
   - Exclude `f` (Extra cushioning pad) **if `courier` is false**.  
   - Exclude `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) **unless explicitly required by untested conditions** (e.g., `first_order` or `member`).  

4. **Seal the Box**:  
   - Call `seal()` **only when** the box contains:  
     - Exactly one unit of **`a`**, **`b`**, and any conditionally required items (`c`, `e`, `f`, `d`).  
     - **No unneeded items** (`x`, `y`, or untested items).  

---

## **Unresolved Uncertainties**

- **`a` and `b`**:  
  - Are they always required, or do they depend on `first_order` or `member`?  
  - No evidence confirms conditional rules beyond their consistent inclusion in successful attempts.  

- **`d` (Tasting sample)**:  
  - Is it required only when `first_order` is true, or under other conditions?  
  - No conflicting data exists, but further testing is needed.  

- **`x` (Brand sticker) and `y` (Coaster)**:  
  - Are they ever required under `member: true` or `first_order: true`?  
  - No evidence supports or contradicts this hypothesis.  

- **`e` (Decorative ribbon)**:  
  - Is it required solely when `gift_wrap` is true, or under other conditions (e.g., `courier`)?  
  - No conflicting data, but further testing is needed.  

---

## **Observation Constraints**

- **Task Success**:  
  - A sealed box with **exactly the required items** and **no unneeded items** is graded as successful.  
  - Including unneeded items (e.g., `c` when `birthday: false`) or omitting required items (e.g., `c` when `birthday: true`) results in failure.  

- **Reward Logic**:  
  - First successful pack of a **required item** earns +1.  
  - First pack of an **unneeded item** earns 0.  
  - Extra copies or invalid calls earn 0.  

---

## **Example Trajectory**

- **Order Attributes**:  
  - `birthday: true`, `gift_wrap: true`, `courier: true`, `first_order: false`, `member: false`  

- **Packing Steps**:  
  1. Pack `a` (Tea) → rewarded +1.  
  2. Pack `b` (Cookies) → rewarded +1.  
  3. Pack `c` (Birthday card) → rewarded +1.  
  4. Pack `e` (Decorative ribbon) → rewarded +1.  
  5. Pack `f` (Extra cushioning pad) → rewarded +1.  
  6. Seal the box.  

- **Result**:  
  - `task_success: true`  
  - `box: ["a", "b", "c", "e", "f"]`  

---

**Note**: This skill applies to the observed profile and attributes. Generalization requires testing across additional order profiles.