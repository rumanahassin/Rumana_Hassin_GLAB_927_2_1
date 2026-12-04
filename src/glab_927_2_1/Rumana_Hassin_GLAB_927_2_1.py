
# GLAB 927.2.1 - Text Analysis Using NLP Techniques
# This program uses NLTK to identify named entities
# and analyze parts of speech in a business document.

import nltk


def main() -> None:

    # Download the language resources needed for NER and POS tagging.
    nltk.download("punkt_tab")
    nltk.download("averaged_perceptron_tagger_eng")
    nltk.download("maxent_ne_chunker_tab")
    nltk.download("words")

    # Task 1: Named Entity Recognition (NER)

    business_document = """
The recent feedback from Acme Corp highlighted issues with the new model of the Omega widget.

Customers from New York and San Francisco have reported delays in shipping.

The CEO of Acme Corp, Jane Doe, mentioned plans to address these concerns by Q3.
"""

    # Tokenization: Split the business document into individual words.
    # This prepares the text for Named Entity Recognition (NER).

    tokens = nltk.word_tokenize(business_document)

    # Part-of-Speech (POS) tagging
    # Identify the grammatical role of each word.
    # POS tags will also help NLTK recognize named entities.

    pos_tags = nltk.pos_tag(tokens)

    # Task 1: Named Entity Recognition (NER)
    # Use POS-tagged words to identify people, organizations,
    # and locations mentioned in the business document.

    named_entities = nltk.ne_chunk(pos_tags)

    # Extract and print only the named entities.
    # Each named entity is represented as an NLTK Tree.

    print("\nTASK 1: EXTRACTED NAMED ENTITIES")

    for entity in named_entities:
        if isinstance(entity, nltk.Tree):
            entity_name = " ".join(word for word, tag in entity.leaves())
            print(entity_name)

    # Task 2: Print named entities with their categories.
    # NLTK assigns labels such as PERSON, ORGANIZATION, and GPE.
    # These are model predictions and may not always be correct.

    print("\nTASK 2: NAMED ENTITIES WITH CATEGORIES")

    for entity in named_entities:
        if isinstance(entity, nltk.Tree):
            entity_name = " ".join(word for word, tag in entity.leaves())
            entity_category = entity.label()

            print(f"{entity_name}: {entity_category}")

    # Task 3: Part-of-Speech (POS) Tagging
    # Display each word and its grammatical category.
    # Examples: NN = noun, VB = verb, JJ = adjective.

    print("\nTASK 3: WORDS AND POS TAGS")

    for word, tag in pos_tags:
        print(f"{word}: {tag}")

    # Observation:
    # NLTK successfully identifies several named entities, but some
    # classifications are inaccurate. For example, Acme Corp is
    # classified as PERSON instead of ORGANIZATION, and San Francisco
    # is classified as PERSON instead of a location (GPE).
    # This demonstrates that NLP models can make classification errors
    # and that human review may be necessary.


if __name__ == "__main__":
    main()
