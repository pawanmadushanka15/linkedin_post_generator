import json

from llm_helper import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException


def remove_surrogates(text):
    return ''.join(
        c for c in text
        if not (0xD800 <= ord(c) <= 0xDFFF)
    )


def calculate_line_count(text):
    return len(
        [line for line in text.split("\n") if line.strip()]
    )


def get_length(line_count):

    if line_count < 5:
        return "Short"

    elif line_count <= 10:
        return "Medium"

    return "Long"


def process_posts(raw_file_path, processed_file_path):

    with open(raw_file_path, encoding="utf-8") as file:
        posts = json.load(file)

    enriched_posts = []

    print(f"Found {len(posts)} posts")

    for i, post in enumerate(posts):

        try:

            print(f"Processing post {i+1}/{len(posts)}")

            text = remove_surrogates(post["text"])

            metadata = extract_metadata(text)

            actual_line_count = calculate_line_count(text)

            metadata["line_count"] = actual_line_count
            metadata["length"] = get_length(actual_line_count)

            enriched_post = {
                **post,
                **metadata
            }

            enriched_posts.append(enriched_post)

        except Exception as e:

            print(f"\nError processing post at index {i}")
            print(f"Error: {e}")

            continue

    with open(
        processed_file_path,
        "w",
        encoding="utf-8"
    ) as outfile:

        json.dump(
            enriched_posts,
            outfile,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"\nSuccessfully processed "
        f"{len(enriched_posts)} posts."
    )


def extract_metadata(post):

    template = """
You are an expert LinkedIn content analyst.

Analyze the LinkedIn post.

Return ONLY valid JSON.

Required keys:

- language
- category
- style
- tags

Rules:

1. language must be one of:
   - English
   - Sinhala
   

2. category must be one of:
   - Artificial Intelligence
   - Machine Learning
   - Data Science
   - Software Engineering
   - Web Development
   - Cloud Computing
   - DevOps
   - Cyber Security
   - Career
   - Education
   - Technology

3. style must be one of:
   - Educational
   - Storytelling
   - Opinion
   - Tutorial
   - Motivational
   - News
   - Career Advice

4. Extract 3 to 5 relevant tags.

5. Tags should be short.

6. Return JSON only.

LinkedIn Post:

{post}
"""

    prompt = PromptTemplate.from_template(template)

    chain = prompt | llm

    response = chain.invoke(
        {
            "post": post
        }
    )

    try:

        parser = JsonOutputParser()

        return parser.parse(response.content)

    except Exception:

        print("\nFailed Metadata Response:")
        print(response.content)

        raise OutputParserException(
            "Unable to parse metadata response."
        )


if __name__ == "__main__":

    process_posts(
        raw_file_path="data/raw_posts.json",
        processed_file_path="data/processed_posts.json"
    )