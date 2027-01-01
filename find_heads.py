import numpy as np

from transformers import AutoTokenizer, TFBertForMaskedLM

MODEL = "bert-base-uncased"
TOP = 5

# relationship: [(sentence, attending word, attended word), ...]
EXAMPLES = {
    "preposition -> its object": [
        ("The cat slept under the old wooden table.", "under", "table"),
        ("He walked into the big empty room.", "into", "room"),
        ("She received a letter from her best friend.", "from", "friend"),
    ],
    "possessive pronoun -> owner": [
        ("Mary quickly lost her keys.", "her", "mary"),
        ("John carefully washed his car.", "his", "john"),
        ("The tired students finally finished their homework.", "their", "students"),
    ],
    "direct object -> verb": [
        ("The boy quickly kicked the ball.", "ball", "kicked"),
        ("My mother happily baked a cake.", "cake", "baked"),
        ("They carefully built a house.", "house", "built"),
    ],
}

def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    model = TFBertForMaskedLM.from_pretrained(MODEL)

    for name, examples in EXAMPLES.items():
        total = 0
        for sentence, source, target in examples:
            inputs = tokenizer(sentence, return_tensors="tf")
            tokens = inputs.tokens()
            result = model(**inputs, output_attentions=True)
            row, column = tokens.index(source), tokens.index(target)
            total = total + np.stack([
                layer[0, :, row, column].numpy() for layer in result.attentions
            ])
        scores = total / len(examples)
        ranked = sorted(
            ((scores[i, k], i + 1, k + 1)
             for i in range(scores.shape[0])
             for k in range(scores.shape[1])),
            reverse=True
        )
        print(f"\n{name}")
        for score, layer, head in ranked[:TOP]:
            print(f"  Layer {layer}, Head {head}: {score:.2f}")


if __name__ == "__main__":
    main()
