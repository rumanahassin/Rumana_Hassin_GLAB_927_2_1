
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
- CEO of Acme Corp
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

## Project Structure

```text
Rumana_Hassin_GLAB_927_2_1/
├── src/
│   └── glab_927_2_1/
│       ├── __init__.py
│       └── Rumana_Hassin_GLAB_927_2_1.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

The NLP analysis is organized within a main() function, allowing the program to run independently or through the configured application entry point without duplicating code.

## How to Run the Project

**Prerequisites:** Python 3.13, Git, and uv installed.

1. Clone the repository:

```bash
git clone https://github.com/rumanahassin/Rumana_Hassin_GLAB_927_2_1.git
```

2. Navigate into the project:

```bash
cd Rumana_Hassin_GLAB_927_2_1
```

3. Install the project dependencies:

```bash
uv sync --locked
```

4. Run the Python program using either of the following methods.

### Method 1: Direct Python Execution

```bash
uv run python src/glab_927_2_1/Rumana_Hassin_GLAB_927_2_1.py
```

### Method 2: Application Entry Point

```bash
uv run glab-927-2-1
```

Both methods execute the same NLP analysis and display the results for all three tasks.

The program downloads the required NLTK language resources when executed. An internet connection may be required when downloading these resources for the first time.

## Troubleshooting

If Windows encounters a hardlink error during dependency installation, use copy mode:

```bash
uv sync --locked --link-mode=copy
```

The program can also be executed using copy mode:

```bash
uv run --link-mode=copy python src/glab_927_2_1/Rumana_Hassin_GLAB_927_2_1.py
```

Or through the application entry point:

```bash
uv run --link-mode=copy glab-927-2-1
```

If the project is moved to another directory, the virtual environment may need to be recreated because it can contain references to its original location.

## Key Learning Outcomes

Through this project, I learned how to:

- Tokenize text into individual words.
- Apply POS tagging to identify grammatical categories.
- Use NLTK to recognize named entities.
- Extract and classify people, organizations, and locations.
- Interpret NLP results and recognize model limitations.
- Manage Python dependencies using uv.
- Structure a Python program using a main() function.
- Configure and test an application entry point.
- Troubleshoot Python virtual environment and dependency installation issues.
- Use Git and GitHub for version control.

## Observations and Limitations

NLTK successfully identifies several named entities, but some classifications are inaccurate.

For example, Acme Corp is classified as PERSON instead of ORGANIZATION, while San Francisco is classified as PERSON instead of GPE.

These results demonstrate that NLP models are not always accurate and that human review may be necessary when interpreting automated text analysis.

## Author

Rumana Hassin

Per Scholas — AI Training Program

## Repository

https://github.com/rumanahassin/Rumana_Hassin_GLAB_927_2_1
