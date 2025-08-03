import base64

def encode_text(plain_text):
    if not plain_text:
        return "Input cannot be empty!"
    # Encode plain text to Base64
    encoded_bytes = base64.b64encode(plain_text.encode('utf-8'))
    return encoded_bytes.decode('utf-8')

def decode_text(encoded_text):
    if not encoded_text:
        return "Input cannot be empty!"
    try:
        # Decode Base64 to plain text
        decoded_bytes = base64.b64decode(encoded_text)
        return decoded_bytes.decode('utf-8')
    except Exception as e:
        return f"Error: Invalid Base64 input. ({e})"

def main():
    print("=== Base64 Encoder/Decoder ===")
    print("Select an option:")
    print("1. Encode text to Base64")
    print("2. Decode Base64 to text")
    choice = input("Enter 1 or 2: ")

    if choice == '1':
        text = input("Enter text to encode: ")
        result = encode_text(text)
        print(f"\nBase64 Encoded: {result}")
    elif choice == '2':
        text = input("Enter Base64 string to decode: ")
        result = decode_text(text)
        print(f"\nDecoded Text: {result}")
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
