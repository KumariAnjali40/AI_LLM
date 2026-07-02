from transformers import AutoTokenizer

models = {
    # WordPiece
    # Vocabulary Size(30K)
    "MiniLM": "sentence-transformers/all-MiniLM-L6-v2", 
    "BGE-small": "BAAI/bge-small-en-v1.5",
    "E5-base": "intfloat/e5-base-v2"
}

# text = "Python is a programming language."
# text = "मेरा नाम अंजलि है।"
text = "I love AI ❤️🚀"

print("=" * 100)
print("INPUT TEXT")
print("=" * 100)
print(text)

print("\n")

for model_name, model_path in models.items():

    print("=" * 100)
    print(model_name)
    print("=" * 100)

    tokenizer = AutoTokenizer.from_pretrained(model_path)

    tokens = tokenizer.tokenize(text)

    ids = tokenizer.encode(text)

    print("Tokenizer :", tokenizer.__class__.__name__)
    print()

    print("Tokens")
    print(tokens)
    print()

    print("Token IDs")
    print(ids)
    print()

    print("Token Count :", len(ids))
    print("\n")