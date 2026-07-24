import pandas as pd
from langchain_core.documents import Document
from config import DATASET_PATH


class BhagavadGitaLoader:

    def __init__(self):
        self.dataset_path = DATASET_PATH

    def load_data(self):        
        df = pd.read_csv(self.dataset_path)

        required_columns = [
            "ID",
            "Chapter",
            "Verse",
            "Shloka",
            "EngMeaning",
            "HinMeaning"
        ]

        missing_columns = [
            column
            for column in required_columns
            if column not in df.columns
        ]
    
        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        return df

    def create_documents(self, df):
        documents = []

        for _, row in df.iterrows():

            page_content = f"""
    Chapter: {row['Chapter']}

    Verse: {row['Verse']}

    Shloka:
    {row['Shloka']}

    English Meaning:
    {row['EngMeaning']}

    Hindi Meaning:
    {row['HinMeaning']}
    """

            metadata = {
                "id": row["ID"],
                "chapter": row["Chapter"],
                "verse": row["Verse"]
            }

            documents.append(
                Document(
                    page_content=page_content,
                    metadata=metadata
                )
            )

        return documents