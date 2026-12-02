import csv
import os
import re
import math
from collections import Counter


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "career_knowledge_base.csv")


def tokenize(text):
    return re.findall(r"[a-zA-Z0-9]+", str(text).lower())


def calculate_tfidf(documents):
    tokenized_docs = [tokenize(doc) for doc in documents]

    document_count = len(tokenized_docs)

    document_frequency = Counter()

    for tokens in tokenized_docs:
        document_frequency.update(set(tokens))

    vectors = []

    for tokens in tokenized_docs:
        term_frequency = Counter(tokens)
        vector = {}

        for word, count in term_frequency.items():
            tf = count / len(tokens) if tokens else 0
            idf = math.log(
                (1 + document_count) /
                (1 + document_frequency[word])
            ) + 1

            vector[word] = tf * idf

        vectors.append(vector)

    return vectors


def cosine_similarity(vec1, vec2):
    common_words = set(vec1) & set(vec2)

    dot_product = sum(
        vec1[word] * vec2[word]
        for word in common_words
    )

    norm1 = math.sqrt(sum(value ** 2 for value in vec1.values()))
    norm2 = math.sqrt(sum(value ** 2 for value in vec2.values()))

    if norm1 == 0 or norm2 == 0:
        return 0

    return dot_product / (norm1 * norm2)


def recommend_careers(student_skills, student_interests):

    with open(DATA_PATH, "r", encoding="utf-8-sig") as file:
        career_data = list(csv.DictReader(file))

    student_profile = " ".join(
        student_skills + student_interests
    )

    career_profiles = [
        row["required_skills"] + " " +
        row["interests"] + " " +
        row["description"]
        for row in career_data
    ]

    documents = career_profiles + [student_profile]

    vectors = calculate_tfidf(documents)

    student_vector = vectors[-1]

    results = []

    for index, career in enumerate(career_data):

        score = cosine_similarity(
            student_vector,
            vectors[index]
        ) * 100

        career["match_score"] = score
        results.append(career)

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results[:3]