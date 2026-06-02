import streamlit as st

from few_shot import FewShotPosts
from post_generator import generate_post


LENGTH_OPTIONS = [
    "Short",
    "Medium",
    "Long"
]

LANGUAGE_OPTIONS = [
    "English",
    "Sinhala"
]

STYLE_OPTIONS = [
    "Educational",
    "Storytelling",
    "Opinion",
    "Tutorial",
    "Motivational",
    "News",
    "Career Advice"
]


def main():

    st.set_page_config(
        page_title="LinkedIn Post Generator",
        page_icon="🚀"
    )

    st.title("🚀 LinkedIn Post Generator")

    fs = FewShotPosts()

    tags = fs.get_tags()

    col1, col2 = st.columns(2)

    with col1:

        selected_tag = st.selectbox(
            "Topic",
            tags
        )

        selected_style = st.selectbox(
            "Writing Style",
            STYLE_OPTIONS
        )

    with col2:

        selected_length = st.selectbox(
            "Length",
            LENGTH_OPTIONS
        )

        selected_language = st.selectbox(
            "Language",
            LANGUAGE_OPTIONS
        )

    number_of_posts = st.slider(
        "Number of Posts",
        1,
        5,
        1
    )

    if st.button("Generate Posts"):

        with st.spinner("Generating..."):

            for i in range(number_of_posts):

                post = generate_post(
                    length=selected_length,
                    language=selected_language,
                    tag=selected_tag,
                    style=selected_style
                )

                st.markdown(f"### Post {i+1}")

                st.text_area(
                    "",
                    value=post,
                    height=350,
                    key=f"post_{i}"
                )

                st.divider()


if __name__ == "__main__":
    main()