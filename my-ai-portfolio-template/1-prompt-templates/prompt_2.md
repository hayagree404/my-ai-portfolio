# Prompt 02: Constraints

**Task:** Summarise the text

## Weak prompt (before)
```
Summarise the text below:

TEXT: Photosynthesis is how plants, algae and some bacteria use light energy to make food (glucose) from carbon dioxide and water, releasing oxygen as a by-product.

Overall equation:

6CO₂ + 6H₂O + light energy → C₆H₁₂O₆ + 6O₂

It happens mainly in the chloroplasts of leaf cells, where the green pigment chlorophyll absorbs mostly red and blue light and reflects much of the green, which is why leaves look green. It has two linked stages.

1. Light-dependent reactions (in the thylakoid membranes)
Light energy excites electrons in chlorophyll. Water is split to replace those electrons, which releases oxygen. The energy from the moving electrons is used to make ATP and NADPH, two short-term energy carriers.

2. Calvin cycle (in the stroma)
This stage doesn't use light directly. The enzyme RuBisCO attaches CO₂ to a five-carbon molecule called RuBP. Using the ATP and NADPH from the first stage, the cycle produces a three-carbon sugar (G3P), which the plant uses to build glucose, starch and cellulose. RuBP is regenerated so the cycle can continue.

Why it matters: photosynthesis supplies the energy at the base of almost every food chain, provides the oxygen we breathe and removes CO₂ from the atmosphere.

The main factors that limit its rate are light intensity, CO₂ concentration, temperature and water supply.

ROLE: Your a biology teacher 
TASK: Explain photosynthesis to class eight students 
CONTEXT: They are studying for their exams
INSTRUCTIONS: Explain in 5 bullet points, within 100 words

Meaning: Photosynthesis is the process by which green plants make their own food using sunlight.
Place: It occurs mainly in the leaves, inside chloroplasts, which contain a green pigment called chlorophyll.
Raw materials: Plants take in carbon dioxide through tiny pores called stomata and absorb water through their roots.
Equation: Carbon dioxide + Water → (sunlight, chlorophyll) → Glucose + Oxygen
Importance: It provides food for living things and releases the oxygen we breathe. Extra glucose is stored as starch.

```

## Improved prompt (after)
```
Summarise the text below:
CONSTRAINTS:
- Maximum 60 words
- Exactly 3 bullet points
- No technical jargon
- Do not add facts that are not
  in the text

TEXT: Photosynthesis is how plants, algae and some bacteria use light energy to make food (glucose) from carbon dioxide and water, releasing oxygen as a by-product.

Overall equation:

6CO₂ + 6H₂O + light energy → C₆H₁₂O₆ + 6O₂

It happens mainly in the chloroplasts of leaf cells, where the green pigment chlorophyll absorbs mostly red and blue light and reflects much of the green, which is why leaves look green. It has two linked stages.

1. Light-dependent reactions (in the thylakoid membranes)
Light energy excites electrons in chlorophyll. Water is split to replace those electrons, which releases oxygen. The energy from the moving electrons is used to make ATP and NADPH, two short-term energy carriers.

2. Calvin cycle (in the stroma)
This stage doesn't use light directly. The enzyme RuBisCO attaches CO₂ to a five-carbon molecule called RuBP. Using the ATP and NADPH from the first stage, the cycle produces a three-carbon sugar (G3P), which the plant uses to build glucose, starch and cellulose. RuBP is regenerated so the cycle can continue.

Why it matters: photosynthesis supplies the energy at the base of almost every food chain, provides the oxygen we breathe and removes CO₂ from the atmosphere.

The main factors that limit its rate are light intensity, CO₂ concentration, temperature and water supply.

ROLE: Your a biology teacher 
TASK: Explain photosynthesis to class eight students 
CONTEXT: They are studying for their exams
INSTRUCTIONS: Explain in 5 bullet points, within 100 words

Meaning: Photosynthesis is the process by which green plants make their own food using sunlight.
Place: It occurs mainly in the leaves, inside chloroplasts, which contain a green pigment called chlorophyll.
Raw materials: Plants take in carbon dioxide through tiny pores called stomata and absorb water through their roots.
Equation: Carbon dioxide + Water → (sunlight, chlorophyll) → Glucose + Oxygen
Importance: It provides food for living things and releases the oxygen we breathe. Extra glucose is stored as starch.

```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 3 | 2 | 5 |
| ChatGPT | after | 5 | 3 | 3 | 5 |
| Gemini | before | 5 | 4 | 2 | 5 |
| Gemini | after | 5 | 5 | 3 | 5 |
| Claude | before | 5 | 4 | 3 | 5 |
| Claude | after | 5 | 5 | 4 | 5 |
| Copilot | before | 5 | 4 | 3 | 5 |
| Copilot | after | 5 | 5 | 4 | 5 |

## Failure observed
Summary is big and not easy to read before constraints 

## Change made
I used constraints 

## Result after change
Improved

## Honest conclusion
Constraints improved in delivering exactly what i wanted 
