import socket

print("DNS Lookup Tool (Type 'exit' to quit)")

# The while True loop keeps the program running indefinitely
while True:
    # Ask the user to enter a website name.
    # .strip() removes any accidental spaces before or after the input.
    website = input("\nEnter a website: ").strip()

    # Check if the user typed "exit" (converted to lowercase to catch "EXIT" or "Exit")
    if website.lower() == "exit":
        print("Exiting program...")
        break  # This immediately stops the loop
        
    # If the user just presses Enter without typing anything, skip to the next loop
    if not website:
        continue

    try:
        # Ask the operating system to convert the domain name
        # (like google.com) into an IP address using DNS.
        ip = socket.gethostbyname(website)

        print("=== DNS Result ===")
        print("Website   :", website)
        print("IP Address:", ip)

    except Exception as e:
        # If something goes wrong, Python prints the error 
        # and then loops right back to the input prompt.
        print("Error:", e) 
