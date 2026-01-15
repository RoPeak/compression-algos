import os

# Dynamically grab a list of the available resource files
RESOURCE_FILE_PATH = os.getcwd() + os.path.sep + "Resource"
RESOURCE_FILES = {FILE: RESOURCE_FILE_PATH + os.path.sep + FILE for FILE in os.listdir(RESOURCE_FILE_PATH)}
print(RESOURCE_FILES)

# Define output directory for encoded data
OUTPUT_FILE_PATH = os.getcwd() + os.path.sep + "Output"
if not os.path.exists(OUTPUT_FILE_PATH):
    os.mkdir(OUTPUT_FILE_PATH)

# Encode using LZW algorithm
def encode(data, file_name=None):
    """Compress the given string into a list of output symbols"""
    # Build the dictionary
    dict_size = 256
    dictionary = {chr(i): i for i in range(dict_size)}
    
    string = ""     # Null string
    compressed = [] # Variable to store result

    # Iterate through input symbols
    for symbol in data:
        string_with_symbol = string + symbol
        if string_with_symbol in dictionary:
            string = string_with_symbol
        else:
            compressed.append(dictionary[string])
            # Add new pattern to dictionary
            dictionary[string_with_symbol] = dict_size
            dict_size += 1
            string = symbol

    if string in dictionary:
        compressed.append(dictionary[string])
    
    # Optionally output compressed data to file (if an output file has been supplied)
    if file_name:
        with open(file_name, "w", encoding="utf8") as f:
            for data_item in compressed:
                f.write(str(data_item) + "\n")  # Fixed: was 'writeline', now 'write'
    
    return compressed

# Decode using LZW algorithm
def decode(data=None, file_name=None):
    # If a file has been supplied, read data from file
    if file_name:
        data = []
        with open(file_name, "r", encoding="utf8") as f:
            for line in f:
                data.append(int(line.strip()))

    # Initialise variables
    next_code = 256
    decompressed = ""
    string = ""

    # Build the dictionary
    dictionary_size = 256
    dictionary = {x: chr(x) for x in range(dictionary_size)}

    # Iterate through the codes
    for code in data:
        if not (code in dictionary):
            dictionary[code] = string + string[0]
        decompressed += dictionary[code]
        if not (len(string) == 0):
            dictionary[next_code] = string + dictionary[code][0]
            next_code += 1
        string = dictionary[code]
    
    return decompressed

# Method to verify the compression by decoding and comparing to the original text
def verifyCompression(encoded, file_path):
    print("Verifying...")
    
    # Grab the original file
    with open(file_path, "r", encoding="utf8") as f:
        original = f.read()
    
    decompress = decode(encoded)

    print("Verification complete!")

    return original == decompress

def main():
    for text, file_path in RESOURCE_FILES.items():
        print("===========================")
        
        # Encode the current file
        print("Encoding for " + text)
        with open(file_path, "r", encoding="utf8") as f:
            data = f.read()
        temp = encode(data, OUTPUT_FILE_PATH + os.path.sep + text)
        print("Encoded!")

        print("Would you like me to verify the compression? (y/n)")
        ans = input(">>> ")
        if ans != "y":
            print("Okay! Continuing to next file")
            print("===========================")
            continue
        
        result = verifyCompression(temp, file_path)
        if result:
            print("Total lossless compression achieved for " + text + "!")
        else:
            print("I'm sorry, something went wrong.")
        
        print("===========================")
        
if __name__ == '__main__':
    main()