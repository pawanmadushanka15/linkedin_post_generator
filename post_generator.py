from llm_helper import llm
from few_shot import FewShotPosts


few_shot = FewShotPosts()


def get_length_str(length):

    if length == "Short":
        return "3-5 lines"

    if length == "Medium":
        return "6-10 lines"

    if length == "Long":
        return "11-20 lines"

    return "6-10 lines"


def generate_post(
        length,
        language,
        tag,
        style
):

    prompt = get_prompt(
        length,
        language,
        tag,
        style
    )

    response = llm.invoke(prompt)

    return response.content


def get_prompt(
        length,
        language,
        tag,
        style
):

    length_str = get_length_str(length)

    examples = few_shot.get_filtered_posts(
        length,
        language,
        tag,
        style
    )

    prompt = f"""
Generate a high-quality LinkedIn post.

Requirements:

Topic: {tag}

Length: {length_str}

Language: {language}

Writing Style: {style}

Rules:

1. No preamble.

2. No title.

3. Write naturally like a LinkedIn creator.

4. Use spacing and formatting suitable for LinkedIn.

5. End with a thought-provoking question or call-to-action when appropriate.

6. Match the requested writing style.

7. Generate original content.
Do not copy examples.

"""

    if len(examples) > 0:

        prompt += """

Use the following examples only as style references.

"""

        for i, post in enumerate(examples[:2]):

            prompt += f"""

Example {i + 1}

{post['text']}

"""

    return prompt


if __name__ == "__main__":

    print(
        generate_post(
            length="Medium",
            language="English",
            tag="AI",
            style="Educational"
        )
    )