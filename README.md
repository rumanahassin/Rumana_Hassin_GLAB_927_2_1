# GLAB 927.2.1 — Text Analysis Using NLP Techniques

## Project Overview

This project demonstrates how to use Python and the Natural Language Toolkit (NLTK) to analyze a business document using Natural Language Processing (NLP) techniques.

The program performs three main tasks:

1. Named Entity Recognition (NER)
2. Named Entity Classification
3. Part-of-Speech (POS) Tagging

## Technologies Used

- Python 3.13
- NLTK (Natural Language Toolkit)
- NumPy (required by the NLTK named entity classifier)
- uv (Python package and environment manager)
- Visual Studio Code
- Git and GitHub

## Task 1: Named Entity Recognition (NER)

The program analyzes a sample business document discussing customer feedback, product issues, shipping delays, and company leadership.

Using NLTK, the program identifies named entities such as:

- Acme Corp
- Omega
- New York
- San Francisco
- Jane Doe

The program extracts and displays the named entities identified by NLTK.

## Task 2: Named Entity Classification

The program displays each extracted entity alongside its predicted category.

NLTK uses categories such as:

- PERSON — A person's name
- ORGANIZATION — A company or organization
- GPE — A geopolitical entity, such as a city or country

**Example output:**

```text
Acme Corp: PERSON
Omega: GPE
New York: GPE
San Francisco: PERSON
CEO of Acme Corp: ORGANIZATION
Jane Doe: PERSON
```

These are the actual predictions from the NLTK model. Some classifications are incorrect, demonstrating the limitations of automated NLP.

## Task 3: Part-of-Speech (POS) Tagging

The program identifies the grammatical role of each word in the business document.

Examples of POS tags include:

| Tag | Meaning |
|---|---|
| NN | Singular noun |
| NNS | Plural noun |
| NNP | Proper noun |
| VB | Base-form verb |
| VBD | Past-tense verb |
| JJ | Adjective |
| DT | Determiner |

**Example output:**

```text
The: DT
recent: JJ
feedback: NN
from: IN
Acme: NNP
Corp: NNP
highlighted: VBD
```

## How to Run the Project

**Prerequisites:** Python 3.13 and uv installed.

1. Clone the repository:

```bash
git clone https://github.com/rumanahassin/GLAB_927_2_1.git
```

2. Navigate into the project:

```bash
cd GLAB_927_2_1
```

3. Install the project dependencies:

```bash
uv sync
```

4. Run the Python program:

```bash
uv run python src/glab_927_2_1/business_text_analysis.py
```

The program downloads the required NLTK language resources when executed and displays the results for all three tasks.

## Key Learning Outcomes

Through this project, I learned how to:

- Tokenize text into individual words.
- Apply POS tagging to identify grammatical categories.
- Use NLTK to recognize named entities.
- Extract and classify people, organizations, and locations.
- Interpret NLP results and recognize model limitations.
- Manage Python dependencies using uv.
- Use Git and GitHub for version control.

## Observations and Limitations

NLTK successfully identifies several named entities, but some classifications are inaccurate.

For example, Acme Corp is classified as PERSON instead of ORGANIZATION, while San Francisco is classified as PERSON instead of GPE.

These results demonstrate that NLP models are not always accurate and that human review may be necessary when interpreting automated text analysis.

## Author

Rumana Hassin

Per Scholas — AI Training Program

## Repository

https://github.com/rumanahassin/GLAB_927_2_1
