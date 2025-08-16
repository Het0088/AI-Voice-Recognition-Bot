import os
import random
import json
import pickle
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neural_network import MLPClassifier
import datetime
from collections import defaultdict

class JarvisBrain:
    def __init__(self):
        """Initialize the JARVIS brain with neural network capabilities"""
        self.intents_file = "intents.json"
        self.model_file = "jarvis_brain_model.pkl"
        self.vectorizer_file = "vectorizer.pkl"
        self.classes_file = "classes.pkl"
        self.conversation_history_file = "conversation_history.json"
        self.conversation_history = []
        
        # Load conversation history if it exists
        if os.path.exists(self.conversation_history_file):
            try:
                with open(self.conversation_history_file, 'r') as f:
                    self.conversation_history = json.load(f)
                print(f"Loaded {len(self.conversation_history)} previous conversations")
            except:
                self.conversation_history = []
        
        # Create default intents file if it doesn't exist
        if not os.path.exists(self.intents_file):
            self.create_default_intents()
        
        # Load intents first to ensure it's available
        with open(self.intents_file, 'r') as f:
            self.intents = json.load(f)
        
        # Check if model exists, otherwise train it
        if os.path.exists(self.model_file) and os.path.exists(self.vectorizer_file) and os.path.exists(self.classes_file):
            self.load_model()
            print("JARVIS Brain loaded from existing model!")
        else:
            # Train the model
            self.train_model()
            print("JARVIS Brain trained successfully!")
        
        self.is_enabled = True
    
    def create_default_intents(self):
        """Create a default intents file if none exists"""
        default_intents = {
            "intents": [
                {
                    "tag": "greeting",
                    "patterns": [
                        "Hi", "Hey", "Hello", "Good day", "Greetings", "What's up", "How are you", 
                        "Good morning", "Good afternoon", "Good evening", "Hi Jarvis", "Hello Jarvis",
                        "Hey there", "Hi there", "Jarvis hi", "Jarvis hello"
                    ],
                    "responses": [
                        "Hello! How can I help you today?", 
                        "Hi there! What can I do for you?", 
                        "Greetings! How may I assist you?",
                        "Hello! I'm Jarvis, your AI assistant. How can I help?",
                        "Hi! I'm here to assist you. What do you need?"
                    ]
                },
                {
                    "tag": "goodbye",
                    "patterns": [
                        "Bye", "See you later", "Goodbye", "I'm leaving", "Have a good day", "cya",
                        "Talk to you later", "I have to go", "I'm off", "Catch you later", "Bye Jarvis",
                        "Goodbye Jarvis", "That's all for now"
                    ],
                    "responses": [
                        "Goodbye!", "See you later!", "Have a great day!", 
                        "Goodbye! Call me when you need assistance.",
                        "Take care! I'll be here when you need me."
                    ]
                },
                {
                    "tag": "thanks",
                    "patterns": [
                        "Thanks", "Thank you", "That's helpful", "Thanks for the help", "I appreciate it",
                        "Thanks Jarvis", "Thank you Jarvis", "That was useful", "You're the best",
                        "Great job", "Well done", "Appreciate your help"
                    ],
                    "responses": [
                        "You're welcome!", "Happy to help!", "Anytime!", "My pleasure!",
                        "Glad I could assist you!", "No problem at all!", "It's what I'm here for!"
                    ]
                },
                {
                    "tag": "about",
                    "patterns": [
                        "Who are you", "What are you", "Tell me about yourself", "What is your name",
                        "What should I call you", "Are you a bot", "Are you human", "Are you AI",
                        "What are you made of", "Who created you", "How do you work"
                    ],
                    "responses": [
                        "I am JARVIS, your AI assistant.", 
                        "I'm JARVIS, designed to help you with various tasks.", 
                        "My name is JARVIS, I'm here to assist you.",
                        "I'm JARVIS, an AI assistant created to make your life easier.",
                        "I'm an AI assistant named JARVIS. I can help you with many tasks and answer questions."
                    ]
                },
                {
                    "tag": "help",
                    "patterns": [
                        "Help", "I need help", "Can you help me", "What can you do", "How do you work",
                        "Show me what you can do", "List your functions", "What are your capabilities",
                        "How can you assist me", "What commands do you know", "Help me with something"
                    ],
                    "responses": [
                        "I can help with various tasks like searching information, controlling your computer, and answering questions. Just tell me what you need!",
                        "I can perform tasks such as web searches, playing music, telling jokes, answering questions, and controlling your computer. What would you like me to do?",
                        "My capabilities include web searches, playing music, telling jokes, answering questions, and computer control. How can I assist you today?",
                        "I can help you with information searches, computer control, music playback, and answering questions. What do you need help with?"
                    ]
                },
                {
                    "tag": "weather",
                    "patterns": [
                        "What's the weather", "How's the weather today", "Is it going to rain", "Temperature today",
                        "Weather forecast", "Will it be sunny", "Is it cold outside", "Weather report",
                        "How hot is it", "Will I need an umbrella", "Weather in my location"
                    ],
                    "responses": [
                        "I can check the weather for you. Please specify a location.",
                        "I'd be happy to tell you the weather. Which city are you interested in?",
                        "To give you weather information, I need to know the location you're asking about.",
                        "I can provide weather updates. Which place would you like to know about?"
                    ]
                },
                {
                    "tag": "joke",
                    "patterns": [
                        "Tell me a joke", "Say something funny", "Make me laugh", "Do you know any jokes",
                        "I need a laugh", "Tell me something funny", "Joke please", "Another joke",
                        "Got any jokes", "One more joke"
                    ],
                    "responses": [
                        "Why don't scientists trust atoms? Because they make up everything!",
                        "What do you call a fake noodle? An impasta!",
                        "Why did the scarecrow win an award? Because he was outstanding in his field!",
                        "I told my wife she was drawing her eyebrows too high. She looked surprised!",
                        "Why don't eggs tell jokes? They'd crack each other up!",
                        "What's the best thing about Switzerland? I don't know, but the flag is a big plus!",
                        "Did you hear about the mathematician who's afraid of negative numbers? He'll stop at nothing to avoid them!",
                        "Why was the math book sad? Because it had too many problems!",
                        "What do you call a parade of rabbits hopping backwards? A receding hare-line!",
                        "Why did the bicycle fall over? Because it was two-tired!"
                    ]
                },
                {
                    "tag": "time",
                    "patterns": [
                        "What time is it", "What's the time", "Tell me the time", "Current time",
                        "Do you have the time", "What's the current time", "Time please",
                        "What hour is it", "Got the time"
                    ],
                    "responses": [
                        "I can tell you the current time. It's {time}.",
                        "The current time is {time}.",
                        "Right now it's {time}.",
                        "It's currently {time}."
                    ]
                },
                {
                    "tag": "date",
                    "patterns": [
                        "What's today's date", "What day is it", "Tell me the date", "Current date",
                        "What's the date today", "What day of the week is it", "What's the date",
                        "Today's date please", "What month is it"
                    ],
                    "responses": [
                        "Today is {date}.",
                        "The current date is {date}.",
                        "It's {date} today.",
                        "Today's date is {date}."
                    ]
                },
                {
                    "tag": "capabilities",
                    "patterns": [
                        "What can you do", "List your features", "What are your capabilities", "How can you help me",
                        "What are your functions", "What are you capable of", "Show me what you can do",
                        "What tasks can you perform", "What are your skills"
                    ],
                    "responses": [
                        "I can perform various tasks like searching the web, playing music, telling jokes, providing information, controlling your computer, and much more. Just ask!",
                        "My capabilities include web searches, playing music, telling jokes, answering questions, computer control, and more. What would you like me to do?",
                        "I can help with web searches, music playback, jokes, information retrieval, computer control, and many other tasks. How can I assist you?",
                        "I'm designed to help with tasks like web searching, playing music, telling jokes, answering questions, and controlling your computer. What do you need?"
                    ]
                },
                {
                    "tag": "feeling_bad",
                    "patterns": [
                        "I feel sad", "I'm depressed", "I'm feeling down", "I'm not feeling well", 
                        "I'm upset", "I feel terrible", "I'm sad", "I'm not happy", "I'm feeling blue",
                        "I am feeling low", "I am really feeling stressed out", "I'm stressed",
                        "I'm anxious", "I'm worried", "I'm feeling stressed"
                    ],
                    "responses": [
                        "I'm sorry to hear you're feeling down. Remember that it's okay to take time for yourself and do things that bring you joy.",
                        "I'm sorry you're feeling this way. Consider talking to someone you trust about your feelings, or perhaps try some relaxation techniques.",
                        "I understand you're not feeling great right now. Taking a short walk or practicing deep breathing might help clear your mind.",
                        "I'm sorry you're feeling this way. Remember that these feelings are temporary and it's okay to seek help if you need it.",
                        "It's normal to feel down sometimes. Try to be kind to yourself and perhaps do something you enjoy to lift your spirits."
                    ]
                },
                {
                    "tag": "music",
                    "patterns": [
                        "Play some music", "I want to listen to music", "Can you play a song", 
                        "Play music", "Music please", "I want to hear a song", "Play some songs",
                        "Put on some music", "I'm in the mood for music"
                    ],
                    "responses": [
                        "I'd be happy to play some music for you. What would you like to listen to?",
                        "Sure, I can play music. Any particular song or artist you'd like to hear?",
                        "I can play music for you. What genre or artist are you in the mood for?",
                        "Ready to play some tunes! What would you like to listen to?"
                    ]
                },
                {
                    "tag": "search",
                    "patterns": [
                        "Search for", "Look up", "Find information about", "I need information on",
                        "Can you search", "Search the web for", "Find me", "Look for",
                        "Get me information about", "Search"
                    ],
                    "responses": [
                        "I'll search for that information for you.",
                        "Let me look that up for you.",
                        "I'll find that information right away.",
                        "Searching for that information now."
                    ]
                },
                {
                    "tag": "price_inquiry",
                    "patterns": [
                        "What is the price of", "How much does it cost", "Price of", "Cost of",
                        "How much is", "What's the price for", "Tell me the price of",
                        "I want to know the price of", "Can you tell me how much", "Price check"
                    ],
                    "responses": [
                        "I can help you find price information. Let me search for that.",
                        "I'll look up the current price for you.",
                        "Let me check the latest pricing information for you.",
                        "I can search for current prices. Let me do that for you."
                    ]
                },
                {
                    "tag": "fallback",
                    "patterns": [],
                    "responses": [
                        "I'm not sure I understand. Could you rephrase that?", 
                        "I don't have an answer for that yet.", 
                        "I'm still learning about that topic.",
                        "I'm not quite sure how to respond to that. Could you try asking in a different way?",
                        "I don't have enough information to answer that properly. Could you provide more details?"
                    ]
                }
            ]
        }
        
        with open(self.intents_file, 'w') as f:
            json.dump(default_intents, f, indent=4)
    
    def train_model(self):
        """Train the neural network model"""
        # Load intents
        with open(self.intents_file, 'r') as f:
            intents = json.load(f)
        
        # Prepare training data
        X_train = []
        y_train = []
        classes = []
        
        # Process patterns and create training data
        for intent in intents['intents']:
            # Skip intents with empty patterns (like fallback)
            if not intent['patterns']:
                if intent['tag'] not in classes:
                    classes.append(intent['tag'])
                continue
            
            for pattern in intent['patterns']:
                X_train.append(pattern)
                y_train.append(intent['tag'])
            if intent['tag'] not in classes:
                classes.append(intent['tag'])
        
        # Ensure we have training data
        if not X_train:
            # Add a default pattern if no patterns exist
            X_train = ["Hello", "Hi", "Hey"]
            y_train = ["greeting", "greeting", "greeting"]
            classes = ["greeting"]
            
            # Add to intents file
            for intent in intents['intents']:
                if intent['tag'] == 'greeting':
                    intent['patterns'] = X_train
                    break
            else:
                intents['intents'].append({
                    'tag': 'greeting',
                    'patterns': X_train,
                    'responses': ["Hello! How can I help you?"]
                })
            
            # Save updated intents
            with open(self.intents_file, 'w') as f:
                json.dump(intents, f, indent=4)
        
        # Create vectorizer
        vectorizer = CountVectorizer(lowercase=True)
        X_train_vec = vectorizer.fit_transform(X_train)
        
        # Save vectorizer and classes
        with open(self.vectorizer_file, 'wb') as f:
            pickle.dump(vectorizer, f)
        
        with open(self.classes_file, 'wb') as f:
            pickle.dump(classes, f)
        
        # Create and train the model
        model = MLPClassifier(hidden_layer_sizes=(128, 64), activation='relu', max_iter=1000)
        model.fit(X_train_vec, y_train)
        
        # Save the model
        with open(self.model_file, 'wb') as f:
            pickle.dump(model, f)
        
        # Set the attributes directly
        self.vectorizer = vectorizer
        self.classes = classes
        self.model = model
    
    def load_model(self):
        """Load the trained model and data"""
        try:
            with open(self.vectorizer_file, 'rb') as f:
                self.vectorizer = pickle.load(f)
            
            with open(self.classes_file, 'rb') as f:
                self.classes = pickle.load(f)
            
            with open(self.model_file, 'rb') as f:
                self.model = pickle.load(f)
            
            # Load intents
            with open(self.intents_file, 'r') as f:
                self.intents = json.load(f)
        except Exception as e:
            print(f"Error loading model: {e}")
            # If there's an error loading the model, train it again
            if not os.path.exists(self.intents_file):
                self.create_default_intents()
            
            # Load intents first to ensure it's available
            with open(self.intents_file, 'r') as f:
                self.intents = json.load(f)
            
            # Then train the model
            self.train_model()
            
            # Load the newly trained model
            with open(self.vectorizer_file, 'rb') as f:
                self.vectorizer = pickle.load(f)
            
            with open(self.classes_file, 'rb') as f:
                self.classes = pickle.load(f)
            
            with open(self.model_file, 'rb') as f:
                self.model = pickle.load(f)
    
    def _predict_class(self, sentence):
        """Predict the class of a sentence"""
        try:
            # Vectorize the input sentence
            sentence_vec = self.vectorizer.transform([sentence.lower()])
            
            # Get prediction
            res = self.model.predict_proba(sentence_vec)[0]
            
            # Lower threshold for better matching
            ERROR_THRESHOLD = 0.1
            results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
            
            # Sort by probability
            results.sort(key=lambda x: x[1], reverse=True)
            
            # If no results above threshold, try to match keywords
            if not results:
                return self._keyword_matching(sentence)
            
            return_list = []
            for r in results:
                return_list.append({'intent': self.classes[r[0]], 'probability': str(r[1])})
            
            return return_list
        except Exception as e:
            print(f"Error in prediction: {e}")
            # Fallback to keyword matching if vectorization fails
            return self._keyword_matching(sentence)
    
    def _keyword_matching(self, sentence):
        """Fallback method to match keywords in the sentence to intents"""
        sentence = sentence.lower()
        matches = []
        
        # Check each intent for keyword matches
        for intent in self.intents['intents']:
            # Skip empty patterns
            if not intent['patterns']:
                continue
            
            # Count how many words from patterns appear in the sentence
            match_count = 0
            total_words = 0
            
            for pattern in intent['patterns']:
                pattern_words = pattern.lower().split()
                total_words += len(pattern_words)
                
                for word in pattern_words:
                    if word in sentence and len(word) > 2:  # Only count words longer than 2 chars
                        match_count += 1
            
            # Calculate match score (percentage of matching words)
            if total_words > 0:
                match_score = match_count / total_words
                if match_score > 0:
                    matches.append({'intent': intent['tag'], 'probability': str(match_score)})
        
        # Sort by match score
        matches.sort(key=lambda x: float(x['probability']), reverse=True)
        
        # If no matches, return fallback
        if not matches:
            return [{'intent': 'fallback', 'probability': '1.0'}]
        
        return matches
    
    def _get_response(self, intents_list, intents_json):
        """Get a response based on the predicted intent"""
        if not intents_list:
            tag = 'fallback'
        else:
            tag = intents_list[0]['intent']
        
        for intent in intents_json['intents']:
            if intent['tag'] == tag:
                result = random.choice(intent['responses'])
                break
        else:
            # If no matching intent is found
            result = "I'm not sure how to respond to that."
        
        # Handle special responses
        if '{time}' in result:
            import datetime
            current_time = datetime.datetime.now().strftime("%H:%M")
            result = result.replace('{time}', current_time)
        
        if '{date}' in result:
            import datetime
            current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
            result = result.replace('{date}', current_date)
        
        return result
    
    def think(self, query):
        """Process a query through the neural network brain and return a response"""
        if not self.is_enabled:
            return "I'm sorry, my brain is not enabled."
        
        try:
            # Get prediction
            intents = self._predict_class(query)
            
            # Get response
            response = self._get_response(intents, self.intents)
            
            # Save to conversation history
            self.conversation_history.append({
                "query": query,
                "response": response,
                "intent": intents[0]['intent'] if intents else "unknown",
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            
            # Save conversation history periodically (every 5 conversations)
            if len(self.conversation_history) % 5 == 0:
                self.save_conversation_history()
                
                # Analyze recent conversations to improve model
                self._analyze_conversations()
            
            return response
        except Exception as e:
            print(f"Error in neural processing: {e}")
            return f"I encountered an error while processing your request. {str(e)}"
    
    def _analyze_conversations(self):
        """Analyze recent conversations to improve the model"""
        if len(self.conversation_history) < 10:
            return  # Need at least 10 conversations to analyze
        
        # Get the last 10 conversations
        recent_convs = self.conversation_history[-10:]
        
        # Count fallback responses
        fallback_count = 0
        fallback_queries = []
        
        for conv in recent_convs:
            if conv['intent'] == 'fallback':
                fallback_count += 1
                fallback_queries.append(conv['query'])
        
        # If more than 30% of responses are fallbacks, try to improve the model
        if fallback_count > 3:
            print(f"Detected {fallback_count} fallback responses. Attempting to improve model...")
            
            # Group similar fallback queries
            query_groups = defaultdict(list)
            
            for query in fallback_queries:
                # Use the first word as a simple grouping key
                key_word = query.split()[0] if query.split() else "unknown"
                query_groups[key_word].append(query)
            
            # For each group with more than 1 query, create a new intent
            for key, queries in query_groups.items():
                if len(queries) > 1:
                    tag = f"learned_{key}"
                    patterns = queries
                    responses = [f"I notice you've asked about '{key}' several times. I'm learning to respond better to these questions."]
                    
                    # Add to intents
                    self.add_training_data(tag, patterns, responses)
                    print(f"Added new intent '{tag}' with {len(patterns)} patterns")
            
            return True
        
        return False
    
    def save_conversation_history(self):
        """Save the conversation history to a file"""
        try:
            # Keep only the last 100 conversations to avoid the file getting too large
            if len(self.conversation_history) > 100:
                self.conversation_history = self.conversation_history[-100:]
            
            with open(self.conversation_history_file, 'w') as f:
                json.dump(self.conversation_history, f, indent=4)
            
            return True
        except Exception as e:
            print(f"Error saving conversation history: {e}")
            return False
    
    def get_recent_conversations(self, count=5):
        """Get the most recent conversations"""
        if not self.conversation_history:
            return "No previous conversations found."
        
        recent = self.conversation_history[-count:]
        result = "Recent conversations:\n"
        
        for i, conv in enumerate(recent):
            result += f"{i+1}. You: {conv['query']}\n   JARVIS: {conv['response']}\n   ({conv['timestamp']})\n\n"
        
        return result
    
    def get_weather(self, location):
        """Get weather information for a specific location"""
        return f"I would show weather for {location} here if connected to a weather API."
    
    def search_knowledge(self, query):
        """Search for specific knowledge or facts"""
        return f"I would search for information about '{query}' if connected to a knowledge database."
    
    def add_training_data(self, tag, patterns, responses):
        """Add new training data to the model"""
        # Load intents
        with open(self.intents_file, 'r') as f:
            intents = json.load(f)
        
        # Check if tag exists
        for intent in intents['intents']:
            if intent['tag'] == tag:
                # Add new patterns and responses
                intent['patterns'].extend(patterns)
                intent['responses'].extend(responses)
                break
        else:
            # Create new intent
            intents['intents'].append({
                'tag': tag,
                'patterns': patterns,
                'responses': responses
            })
        
        # Save intents
        with open(self.intents_file, 'w') as f:
            json.dump(intents, f, indent=4)
        
        # Retrain model
        self.train_model()
        
        return f"Added new training data for '{tag}' and retrained the model."

# For testing the brain functionality directly
if __name__ == "__main__":
    brain = JarvisBrain()
    
    while True:
        query = input("You: ")
        if query.lower() == 'quit':
            break
        
        response = brain.think(query)
        print(f"JARVIS: {response}") 