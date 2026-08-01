
def load_training_text():
   raise NotImplementedError

class SimpleTokenizer:
    def __init__(self, training_text):
        self.token_to_id: dict[str, int] = {}
        self.id_to_token: dict[int, str] = {}

    def tokenize(self, text):
        raise NotImplementedError

    def encode(self, text):
        raise NotImplementedError

    def decode(self, token_ids):
        raise NotImplementedError


if __name__ == "__main__":
    training_text = load_training_text()
    tokenizer = SimpleTokenizer(training_text)
