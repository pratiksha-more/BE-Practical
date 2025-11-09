import heapq


class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    # for priority queue
    def __lt__(self, other):
        return self.freq < other.freq


# Function to build Huffman Tree
def build_huffman_tree(char_freq):
    heap = [HuffmanNode(char, freq) for char, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]


# Generate Huffman Codes
def generate_codes(node, code="", code_dict=None):
    if code_dict is None:
        code_dict = {}

    if node.char is not None:
        code_dict[node.char] = code
    else:
        generate_codes(node.left, code + "0", code_dict)
        generate_codes(node.right, code + "1", code_dict)
    return code_dict


# Encode a string
def encode_string(s, codes):
    encoded = "".join([codes[ch] for ch in s])
    return encoded


# Decode a string
def decode_string(encoded, root):
    decoded = ""
    node = root
    for bit in encoded:
        node = node.left if bit == "0" else node.right
        if node.left is None and node.right is None:
            decoded += node.char
            node = root
    return decoded


# ------------------- MENU-DRIVEN PROGRAM -------------------

char_freq = {}
codes = {}
root = None
encoded_string = ""

while True:
    print("\n==============================")
    print("   HUFFMAN ENCODING MENU")
    print("==============================")
    print("1. Build Huffman Tree")
    print("2. Display Character and Huffman Code")
    print("3. Encode a String")
    print("4. Decode a String")
    print("5. Exit")
    print("==============================")

    choice = input("Enter your choice (1-5): ")

    # 1️⃣ Build Huffman Tree
    if choice == '1':
        n = int(input("Enter number of characters: "))
        char_freq = {}
        for i in range(n):
            ch = input(f"Enter character {i+1}: ")
            freq = int(input(f"Enter frequency of '{ch}': "))
            char_freq[ch] = freq

        root = build_huffman_tree(char_freq)
        codes = generate_codes(root)
        print("\n✅ Huffman Tree built successfully!")

    # 2️⃣ Display Huffman Codes
    elif choice == '2':
        if not codes:
            print("⚠️ Build the Huffman tree first!")
        else:
            print("\nCharacter : Huffman Code")
            for ch, code in codes.items():
                print(f"{ch} : {code}")

    # 3️⃣ Encode String
    elif choice == '3':
        if not codes:
            print("⚠️ Build the Huffman tree first!")
        else:
            s = input("Enter the string to encode: ")
            encoded_string = encode_string(s, codes)
            print(f"✅ Encoded String: {encoded_string}")

    # 4️⃣ Decode String
    elif choice == '4':
        if not encoded_string or root is None:
            print("⚠️ Please encode a string first!")
        else:
            decoded = decode_string(encoded_string, root)
            print(f"✅ Decoded String: {decoded}")

    # 5️⃣ Exit
    elif choice == '5':
        print("👋 Exiting Program... Have a great day!")
        break

    else:
        print("❌ Invalid choice! Please enter a valid option.")
