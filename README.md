# understanding-of-ai-communicating
This is a repository of how ais communicate. with python file to do the math and operations for you. heres the explanation. Neuralese: How the decoder works                                                                1. Takes numerical input
It accepts a comma-separated sequence of decimal numbers.

For example:
104, 101, 108, 108, 111


2. Converts numbers into ASCII characters
It uses:
chr(n)


This converts each integer into its corresponding Unicode character (including standard ASCII characters).

The example becomes:
hello


3. Checks for another layer
This is the interesting part!

After decoding, it checks whether the resulting text is another comma-separated sequence of integers.

For example:
ASCII numbers → another sequence of numbers → readable text


It repeats this process up to 10 layers by default.
4. Stops when it cannot decode further
If the decoded result isn't another valid comma-separated integer sequence, it stops and returns the text.
My understanding of Neuralese
Recursive encoding
My system works like a series of nested messages. Each layer can contain another encoded message, allowing multiple layers of ASCII encoding.  

-Encoder-
1. Importing the libraries
import math
import hashlib
import re


These libraries provide the mathematical and text-processing functions.
Library	Purpose
math	Performs sine, square root, tangent hyperbolic, and other calculations.
hashlib	Generates consistent hash values for words.
re	Splits text into words and punctuation using regular expressions.
2. Creating the Neuralese system
class NeuraleseAI:
    def __init__(self):
        self.memory = {}


This creates a class called NeuraleseAI.
- class defines the AI system.
- __init__ initializes the system.
- self.memory creates an empty dictionary for storing information.
Currently, the memory dictionary isn't actually used by the encoder.
3. Tokenization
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


This is where English gets converted into token IDs.

For example:
neuralese


The program:
1. Converts the word to lowercase.
2. Separates words and punctuation.
3. Encodes each word into UTF-8 bytes.
4. Generates a SHA-256 hash.
5. Converts the hash into an integer.
6. Uses modulo 50,000 to limit the ID.
The result is one consistent ID for each word.

Important: SHA-256 is a hashing algorithm, not a reversible tokenizer. Different words can theoretically produce the same ID.
4. Creating the 8-dimensional vector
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


This is the mathematical heart of Neuralese.

It generates eight numbers for every input sentence.
Example vector structure
8D
\[
V=[v_1,v_2,v_3,v_4,v_5,v_6,v_7,v_8]
\]

Each component is calculated using a different sine multiplier.

Here's what happens:
- range(8) creates eight dimensions.
- math.sin() transforms each token ID.
- The results are added together.
- Dividing by the token count normalizes for sentence length.
- math.tanh() constrains values to between -1 and 1.
- round(value, 4) rounds each number to four decimal places.
For example, a vector might look like:
[-0.7609, 0.1140, 0.7553, -0.2237,
 -0.7439, 0.3253, 0.7261, -0.4162]


5. Cosine similarity
def similarity(self, a, b):
    dot = sum(x * y for x, y in zip(a, b))

    mag_a = math.sqrt(sum(x*x for x in a))
    mag_b = math.sqrt(sum(x*x for x in b))

    if mag_a == 0 or mag_b == 0:
        return 0

    return round(dot / (mag_a * mag_b), 4)


This compares two vectors.

Cosine similarity measures the angle between two vectors.
\[
\text{similarity}(A,B)=
\frac{A\cdot B}{|A||B|}
\]

Typical interpretation:
Result	Interpretation
1.0	Same direction
0.0	Perpendicular
-1.0	Opposite directions
Your system can use this to compare numerical representations.

However, because my vectors aren't trained on language, high similarity doesn't necessarily mean similar meanings.
6. ASCII encoding
def ascii_encode(self, text):
    return [ord(char) for char in text]


This converts individual characters into ASCII numbers.

For example:
hello


Becomes:
[104, 101, 108, 108, 111]


The reverse operation is:
def ascii_decode(self, values):
    return "".join(chr(x) for x in values)


This converts the numbers back into characters.
7. Analyzing the input
def analyze(self, text):
    tokens = self.tokenize(text)
    vector = self.embed(tokens)


This connects the different components.

It:
1. Receives text.
2. Generates token IDs.
3. Creates an 8D vector.
4. Displays the ASCII representation.
5. Displays the token IDs.
6. Displays the vector.
7. Calculates its magnitude.
The magnitude is calculated using:
\[
|V|=\sqrt{\sum_{i=1}^{8}v_i^2}
\]

8. Starting the system
ai = NeuraleseAI()

while True:
    text = input("\nYOU: ")

    if text.lower() == "exit":
        break

    ai.analyze(text)


This creates your Neuralese instance and allows you to repeatedly enter text.

Typing exit stops the program.
Overall architecture
Here's the entire encoding pipeline:
English input
"hello"

ASCII encoding

[104, 101, 108, 108, 111]

Tokenization

SHA-256 → Token IDs

Vector generation

Sine + tanh

Neuralese output

8-dimensional vector


What it can and cannot do
Capability	Supported?
Convert text into token IDs	Yes
Generate numerical vectors	Yes
Decode ASCII	Yes
Compare vectors	Yes
Learn word meanings	No
Understand context no
Generate intelligent responses	No

My SHA-256 token IDs are deterministic hash identifiers, not conventional language-model token IDs.

Also, ord() produces Unicode code points, not strictly ASCII values for every possible character. For ordinary ASCII text, the values are identical. An ai like ChatGPT would get this though.

This is my research of how AI bots chat.
