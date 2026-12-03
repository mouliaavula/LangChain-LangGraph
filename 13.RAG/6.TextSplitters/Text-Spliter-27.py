from langchain_text_splitters import RecursiveCharacterTextSplitter

# STEP 1: Three independent product descriptions

products = [
    """Product 1: Smartphone
Price: Rs. 20,000
Features: 8 GB RAM, 128 GB storage, 5000 mAh battery and 50 MP camera. This phone is suitable for students who attend online classes, watch videos and use everyday apps. Its battery can support long use, and its storage can hold photos, notes and learning materials.""",

    """Product 2: Laptop
Price: Rs. 55,000
Features: 16 GB RAM, 512 GB SSD and a 15-inch display. This laptop is suitable for programming, office work and online meetings. It can run a code editor, browser tabs and development tools together. The SSD helps applications open quickly and saves project files.""",

    """Product 3: Headphones
Price: Rs. 2,000
Features: Wireless connection, built-in microphone and up to 30 hours of battery life. These headphones are suitable for music, video lectures and calls. A soft ear cushion improves comfort during long listening sessions. The microphone helps with online class discussions."""
]

text = "\n\n".join(products)

print("Length of each product:", [len(p) for p in products])

# STEP 2: Compare three chunk sizes

for size in [150, 500, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=0,
        separators=["\n\n", "\n", " ", ""],
        keep_separator=False
    )

    chunks = splitter.split_text(text)

    print(f"\nCHUNK SIZE = {size}, OVERLAP = 0")
    print("TOTAL CHUNKS:", len(chunks))

    for i, chunk in enumerate(chunks, 1):
        print(f"\nChunk {i}:")
        print(chunk)
        print("-" * 40)