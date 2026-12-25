import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
texts = [
    "Hello world",
    "Hello World",
    "hello world",
    " Hello world",
    "database",
    "Database",
    "database_connection_timeout",
    "databaseConnectionTimeout",
    "La base de datos no responde",
    "The database is not responding",
    "🚀",
    "INC-2026-12-25-000123",
]

for text in texts:
    tokens = encoding.encode(text)

    print("Original text:", text)
    print("Token IDs:", tokens)
    print("Total tokens:", len(tokens))

    for token in tokens:
        print(token, repr(encoding.decode([token])))
