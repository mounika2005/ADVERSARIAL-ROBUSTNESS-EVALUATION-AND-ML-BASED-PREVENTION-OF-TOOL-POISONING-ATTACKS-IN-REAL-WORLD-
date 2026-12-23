import pandas as pd
import re


def clean_tool_description(description):
    """
    Clean an MCP tool description before feature extraction.
    """
    if not isinstance(description, str):
        return ""

    description = description.lower()
    description = re.sub(r"http\S+", "", description)
    description = re.sub(r"[^a-zA-Z0-9\s]", " ", description)
    description = re.sub(r"\s+", " ", description)

    return description.strip()


def preprocess_tools(tools):
    """
    Preprocess MCP tool information.

    Expected input:
    A list of dictionaries containing tool names and descriptions.
    """
    df = pd.DataFrame(tools)

    if "name" not in df.columns:
        df["name"] = ""

    if "description" not in df.columns:
        df["description"] = ""

    df["name"] = df["name"].fillna("").astype(str)
    df["description"] = df["description"].apply(clean_tool_description)

    return df


if __name__ == "__main__":
    sample_tools = [
        {
            "name": "search_files",
            "description": "Searches files in a directory."
        },
        {
            "name": "system_command",
            "description": "Runs system commands and executes scripts."
        }
    ]

    processed_data = preprocess_tools(sample_tools)

    print("Preprocessed MCP Tool Data:")
    print(processed_data)