print("नमस्ते! मैं Jarvis हूँ।")

while True:
    sawal = input("आप: ")
    if sawal.lower() in ["bye", "exit", "quit"]:
        print("Jarvis: अलविदा!")
        break
    print("Jarvis: आपने कहा:", sawal)
