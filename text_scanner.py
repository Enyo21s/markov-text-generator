#text cleaning
raw_text = "See, you.  laTEr?!| I wannA! go,  HOME!.| It's.,  a BEAUTiful  DAY!"
clean_text = ""
for char in raw_text:
    char = char.lower()
    if char.isalpha():
        clean_text += char
    elif char == " " and clean_text != "" and clean_text[-1] != " ":
        clean_text += " "
#sliding-window extraction
context_size = 3
for i in range(len(clean_text) - context_size):
    context = clean_text[i:i + context_size]
    next_char = clean_text[i + context_size]
    print(f"'{context}'->'{next_char}'")
#interactive seed lookup loop
while True:
    seed = input(f"Enter a {context_size}-character seed (or 'quit' to exit): ").lower()
    if seed == "quit":
        break
    if len(seed) != context_size:
        print(f"Error: The seed must be exactly {context_size} characters long.")
        continue
    match_count = 0
    found_chars = ""
    for i in range(len(clean_text) - context_size):
        context = clean_text[i:i + context_size]
        if context == seed:
            match_count += 1
            next_char = clean_text[i + context_size]
            found_chars += f"'{next_char}' "
    print(f"Matches: {match_count} | Following characters: {found_chars}")