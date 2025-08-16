from basic_brain import JarvisBrain

# Initialize the brain
print("Initializing JARVIS Basic Brain...")
brain = JarvisBrain()

# Test the brain with some queries
test_queries = [
    "Hello there",
    "What's your name?",
    "Tell me a joke",
    "What time is it?",
    "What can you do?",
    "I am feeling low",
    "I am really feeling stressed out",
    "What is the price of iPhone 15",
    "Goodbye"
]

print("\nTesting brain responses:")
print("-----------------------")
for query in test_queries:
    print(f"\nQuery: {query}")
    response = brain.think(query)
    print(f"Response: {response}")

print("\nInteractive mode (type 'quit' to exit):")
print("--------------------------------------")
while True:
    user_input = input("\nYou: ")
    if user_input.lower() == 'quit':
        break
    
    response = brain.think(user_input)
    print(f"JARVIS: {response}") 