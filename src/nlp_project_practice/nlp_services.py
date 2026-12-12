from transformers import pipeline


class NLPOperations:
    def __init__(self) -> None:
        # Option 1: Named Entity Recognition (single paragraph/text input)
        
        self.ner_pipe = pipeline(
            "ner", # type: ignore
            model="dslim/bert-base-NER",
            aggregation_strategy="simple",
        ) # type: ignore

        # Option 2: Sentiment Analysis (single text input)
        self.sentiment_pipe = pipeline(
            "text-classification",
            model="cardiffnlp/twitter-roberta-base-sentiment-latest",
            truncation=True,
            max_length=512,
        )
        # Option 3: Language Detection (single text input)
        self.language_pipe = pipeline(
            "text-classification",
            model="papluca/xlm-roberta-base-language-detection",
            truncation=True,
            max_length=512,
        )

    def do_ner(self, text: str) -> list[dict]:
        return [
            {
                "entity": item["word"],
                "type": item["entity_group"],
                "score": round(float(item["score"]), 4),
            }
            for item in self.ner_pipe(text)
        ]

    def do_sentiment_analysis(self, text: str) -> dict:
        result = self.sentiment_pipe(text)[0]
        return {
            "label": result["label"],
            "score": round(float(result["score"]), 4),
        }

    def do_language_detection(self, text: str) -> dict:
        result = self.language_pipe(text)[0]
        return {
            "language": result["label"],
            "score": round(float(result["score"]), 4),
        }


# model output structures

# Option 1 (NER): [{'entity': 'Sundar Pichai', 'type': 'PER', 'score': 0.9572}, {'entity': 'Google AI', 'type': 'MISC', 'score': 0.9854}, {'entity': 'Mountain View', 'type': 'LOC', 'score': 0.9928}]
# Option 2 (Sentiment): {'label': 'positive', 'score': 0.54}
# Option 3 (Language): {'language': 'en', 'score': 0.8968}