# CS50 AI — Attention

This project is an implementation of the **Attention** assignment from Harvard University's CS50’s Introduction to Artificial Intelligence with Python.

The program uses a pre-trained **BERT** (`bert-base-uncased`) masked language model to predict missing words (`[MASK]`) in text and generates visual attention diagrams across all 12 layers and 12 attention heads (144 visualizations in total).

## Features
* **Masked Token Prediction:** Predicts the top 3 most likely words to replace the `[MASK]` token in any given input sentence.
* **Attention Visualization:** Generates grayscale attention matrices showing how strongly each token attends to every other token across all transformer layers and heads.
* **Self-Attention Analysis:** Includes a detailed linguistic analysis (`analysis.md`) identifying specific syntactic and semantic roles learned by individual attention heads.

## Project Structure
* `mask.py` — Main script that runs BERT predictions and renders attention head diagrams using Pillow.
* `analysis.md` — Written analysis of discovered attention head behaviors with sentence examples.
* `find_heads.py` — Helper script used to inspect and locate notable attention weights across layers.
* `requirements.txt` — Python dependencies required to run the project.
* `assets/fonts/` — Font files used for rendering labels on attention diagrams.

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/JustDanii1/ai50-projects-2024-x-attention.git
   cd ai50-projects-2024-x-attention
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the script:**
   ```bash
   python mask.py
   ```
   When prompted, enter a sentence containing `[MASK]`, for example:
   ```text
   Text: Then I picked up a [MASK] from the table.
   ```

## Example Output
```text
Then I picked up a book from the table.
Then I picked up a pen from the table.
Then I picked up a glass from the table.
```
The script will also save 144 PNG images (`Attention_Layer1_Head1.png` through `Attention_Layer12_Head12.png`) in the project directory.

---
*Note: This repository contains my personal solution for CS50 AI. Please adhere to CS50’s Academic Honesty Policy if you are currently enrolled in the course.*
