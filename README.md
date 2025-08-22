# Image Deduplicator

This project is a tool for finding and removing duplicate images in a directory. It uses a pre-trained model to generate embeddings for each image and then uses FAISS for efficient similarity search. When duplicates are found, the one with the lower resolution is removed.

## Features

-   Finds and removes duplicate images in a directory.
-   Uses a pre-trained model to generate image embeddings.
-   Uses FAISS for efficient similarity search.
-   Compares image resolutions to decide which duplicate to remove.
-   Dry run mode to see which images would be deleted without actually deleting them.

## How it Works

1.  **Load Images:** The script loads all the images from the directory specified in the `.env` file.
2.  **Generate Embeddings:** It then uses a pre-trained model from the Hugging Face `transformers` library to generate a vector representation (embedding) of each image.
3.  **Find Duplicates:** The script uses FAISS to perform a similarity search on the image embeddings. If the similarity between two images is above a certain threshold, they are considered duplicates.
4.  **Remove Duplicates:** For each pair of duplicate images, the one with the lower resolution is removed.

## Installation

To run this project, you need to have Python 3.10 or higher installed.

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/amado-abad/image-dedup
    cd image-dedup
    ```

2.  **Create a virtual environment:**

    A virtual environment is a self-contained directory that contains a specific version of Python and all the necessary packages for a project. This is a good practice to avoid conflicts between different projects.

    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies:**

    This project uses `uv` for package management.

    ```bash
    pip install uv
    uv pip install -r requirements.txt
    ```

## Configuration

1.  **Create a `.env` file:**

    This file will contain the configuration for the project. You can copy the example file:

    ```bash
    cp .env.example .env
    ```

2.  **Edit the `.env` file:**

    Open the `.env` file and set the following variables:

    -   `IMAGE_DIR`: The path to the directory containing the images you want to process.
    -   `SIMILARITY_THRESHOLD`: The similarity threshold for considering two images as duplicates. This should be a value between 0 and 1. A higher value means the images have to be more similar to be considered duplicates.
    -   `MODEL_NAME`: The name of the pre-trained model to use for generating embeddings. You can find models on the [Hugging Face Hub](https://huggingface.co/models?library=transformers&pipeline_tag=image-feature-extraction).
    -   `DRY_RUN`: Set to `True` to see which images would be deleted without actually deleting them. Set to `False` to delete the duplicate images.

## Usage

Once you have configured the `.env` file, you can run the script with the following command:

```bash
python src/main.py
```

The script will print the paths of the deleted files (or the duplicates if `DRY_RUN` is `True`) and also save a `dups` file with the duplicate pairs.

## License

This project is licensed under the Apache License 2.0. See the [LICENSE](LICENSE) file for details.