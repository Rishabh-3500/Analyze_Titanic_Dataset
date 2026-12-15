# Titanic Survival Analysis: Final Report

## 1. Goal
Find out which factors affected survival on the Titanic.

## 2. Data
- 891 passengers, 12 columns
- Missing values: Age (177), Cabin (687), Embarked (2)

## 3. Cleaning
- Filled missing ages with the median age
- Filled missing ports with the most common port
- Replaced Cabin with a HasCabin column (1 = had a cabin)
- Added a FamilySize column

## 4. Key Findings
1. **Overall survival rate:** 38.4%
2. **Gender:** Women survived at 74.2%, men at only 18.9%.
3. **Ticket class:** 1st class 63.0%, 2nd class 47.3%, 3rd class 24.2%.
4. **Class and gender together:** [What did you see in survival_class_sex.png?]
5. **Family size:** [Did small families or people travelling alone do better?]

## 5. Model Results
- Model: Random Forest
- Accuracy: **[your accuracy]%**
- Most important factors: **[top 2-3 from your feature importance chart]**

## 6. Charts
![Gender](figures/survival_by_sex.png)
![Class](figures/survival_by_class.png)
![Class and Gender](figures/survival_class_sex.png)
![Family](figures/survival_by_family.png)
![Importance](figures/feature_importance.png)

## 7. Conclusion
Gender and ticket class were the strongest signs of survival. This fits
the "women and children first" rule and shows that wealth affected survival chances.

## 8. Limitations
- Many ages were missing and had to be estimated
- The model shows patterns, not proven causes