
import math
import hashlib
import re

class NeuraleseAI:
    def __init__(self):
        self.memory = {}

    # Convert words into consistent token IDs
    def tokenize(self, text):
        words = re.findall(r"\w+|[^\w\s]", text.lower())

        tokens = []

        for word in words:
            token_id = int(
                hashlib.sha256(
                    word.encode("utf-8")
                ).hexdigest(), 16
            ) % 50000

            tokens.append((word, token_id))

        return tokens

    # Convert tokens into 8-dimensional vectors
    def embed(self, tokens):
        vector = []

        for dimension in range(8):
            value = sum(
                math.sin(token_id * (dimension + 1))
                for _, token_id in tokens
            )

            value = math.tanh(
                value / max(len(tokens), 1)
            )

            vector.append(round(value, 4))

        return vector

    # Cosine similarity
    def similarity(self, a, b):
        dot = sum(x * y for x, y in zip(a, b))

        mag_a = math.sqrt(sum(x*x for x in a))
        mag_b = math.sqrt(sum(x*x for x in b))

        if mag_a == 0 or mag_b == 0:
            return 0

        return round(dot / (mag_a * mag_b), 4)

    # ASCII representation
    def ascii_encode(self, text):
        return [ord(char) for char in text]

    def ascii_decode(self, values):
        return "".join(chr(x) for x in values)

    # Analyze text
    def analyze(self, text):
        tokens = self.tokenize(text)
        vector = self.embed(tokens)

        print("\n===== NEURALESE ANALYSIS =====")
        print("INPUT:", text)

        print("\nASCII:")
        print(self.ascii_encode(text))

        print("\nTOKEN IDs:")
        print([token_id for _, token_id in tokens])

        print("\nTOKENS:")
        for word, token_id in tokens:
            print(f"{word:15} -> {token_id}")

        print("\n8D VECTOR:")
        print(vector)

        print("\nVECTOR MAGNITUDE:")
        print(round(math.sqrt(sum(x*x for x in vector)), 4))

        return vector


# Start AI
ai = NeuraleseAI()

print("NEURALESE AI INITIALIZED")
print("Type 'exit' to stop.")

while True:
    text = input("\nYOU: ")

    if text.lower() == "exit":
        break

    ai.analyze(text)
