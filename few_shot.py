import json
import pandas as pd


class FewShotPosts:

    def __init__(self, file_path="data/processed_posts.json"):

        self.df = None
        self.unique_tags = None

        self.load_posts(file_path)

    def load_posts(self, file_path):

        with open(file_path, encoding="utf-8") as f:

            posts = json.load(f)

        self.df = pd.json_normalize(posts)

        all_tags = []

        for tags in self.df["tags"]:
            all_tags.extend(tags)

        self.unique_tags = sorted(list(set(all_tags)))

    def get_filtered_posts(
            self,
            length,
            language,
            tag,
            style
    ):

        df = self.df

        filtered = df[
            (df["length"] == length)
            &
            (df["language"] == language)
            &
            (df["style"] == style)
            &
            (df["tags"].apply(lambda x: tag in x))
        ]

        if len(filtered) == 0:

            filtered = df[
                (df["language"] == language)
                &
                (df["tags"].apply(lambda x: tag in x))
            ]

        return filtered.to_dict(orient="records")

    def get_tags(self):

        return self.unique_tags