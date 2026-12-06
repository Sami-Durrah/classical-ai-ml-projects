# Classical AI and Machine Learning Projects

Four university projects covering regression, fuzzy logic, rule-based expert systems and knowledge representation.

| Project | Method | Highlight |
|---|---|---|
| [Salary prediction](#salary-prediction) | Regression | R² = 0.939, 4 models compared, Grid Search |
| [Fuzzy home energy controller](#fuzzy-home-energy-controller) | Fuzzy logic (Mamdani) | 4 inputs, justified membership functions |
| [Laptop selection expert system](#laptop-selection-expert-system) | Rule-based expert system | Branching questions, fallback suggestions |
| [Knowledge-based systems](#knowledge-based-systems) | RDF / SPARQL, frames, semantic network, OOP | Interactive Streamlit app |

---

## Salary prediction
`salary-prediction/` — predict an employee's salary from age, experience, working hours, performance, absences and more.

- Data cleaning: missing values filled with the most frequent value, categorical encoding, train/test split.
- Correlation analysis: years of experience is the strongest predictor (r = 0.88).
- Four regression models compared: Decision Tree, KNN, Random Forest and SVR, with **Grid Search** for SVR (40 combinations × 5 folds); the model is saved with joblib.
- A simpler Linear Regression version reaches **R² = 0.939** on the test set.

![Experience vs salary](salary-prediction/screenshots/experience_vs_salary.png)

The dataset is not included; the notebooks keep their saved outputs.
**Tech:** Python · pandas · scikit-learn · seaborn · joblib

---

## Fuzzy home energy controller
`fuzzy-home-energy/` — a fuzzy-logic system that decides the **operating priority** of home appliances from current conditions instead of fixed rules.

| Variable | Range |
|---|---|
| Device consumption | 0 – 3000 W |
| Time of day | 0 – 24 h |
| Battery level | 0 – 100% |
| Occupants | 0 – 10 |
| **Output:** operating priority | 0 – 100 |

- Membership functions chosen and justified per variable (e.g. triangular for consumption because its states are clearly separated); notes in `design_notes_ar.txt` (Arabic).
- Rule base, **Mamdani** inference and defuzzification, with plots of every membership function and the result.

![Membership functions](fuzzy-home-energy/screenshots/membership_functions.png)

**Tech:** Python · scikit-fuzzy · NumPy · Matplotlib

---

## Laptop selection expert system
`laptop-expert-system/` — asks the user a few questions and recommends a suitable laptop using inference rules.

- Knowledge engine built with **experta** (CLIPS-style facts and rules).
- Interactive questions: preferred brand, budget, main use (study, gaming, design, general) and follow-up questions that depend on the use.
- An extended laptop database; rules filter the options, and if there is no exact match the system suggests the closest ones.

![Expert system session](laptop-expert-system/screenshots/expert_system_session.png)

**Tech:** Python · experta

---

## Knowledge-based systems
`knowledge-based-systems/` — four ways to represent knowledge, with a Streamlit app that brings them together.

| File | Method | Description |
|---|---|---|
| `university_ontology_rdf.ipynb`, `university_ontology.py` | RDF ontology | University ontology (people, courses, departments, enrollment) queried with SPARQL, including RDFS inference via `subClassOf*` |
| `apple_products_frames.py` | Frames | Frames with slots and inheritance from a parent frame |
| `online_store_semantic_network.py` | Semantic network | Directed graph of an online store with networkx, plus Node2Vec embeddings for product recommendation |
| `product_catalog_oop.py` | Object-oriented | Products and stock modeled with classes |
| `app.py` | Streamlit app | Tabs for SPARQL queries, frames, the semantic network and the product catalog |

![Knowledge-based systems app](knowledge-based-systems/screenshots/ui.jpg)

```bash
pip install -r requirements.txt
cd knowledge-based-systems
streamlit run app.py
```
The ontology uses fictional sample people and `example.edu` addresses.
**Tech:** Python · rdflib (RDF, RDFS, SPARQL) · networkx · Streamlit

---

## Setup
```bash
pip install -r requirements.txt
jupyter notebook
```

---
**Sami Durrah AlOmari** · [Portfolio](https://sami-durrah.github.io)
