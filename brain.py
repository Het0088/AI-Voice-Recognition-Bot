import os
import random
import json
import pickle
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from sklearn.neural_network import MLPClassifier
import datetime

# Download necessary NLTK data
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/wordnet')
    # Try to find punkt_tab, if not available, download it
    try:
        nltk.data.find('tokenizers/punkt_tab')
    except LookupError:
        nltk.download('punkt')  # This should include punkt_tab
        nltk.download('wordnet')
        nltk.download('popular')  # Download popular packages which includes punkt_tab
except LookupError:
    nltk.download('punkt')
    nltk.download('wordnet')
    nltk.download('popular')  # Download popular packages which includes punkt_tab

class JarvisBrain:
    def __init__(self):
        """Initialize the JARVIS brain with neural network capabilities"""
        self.lemmatizer = WordNetLemmatizer()
        self.intents_file = "intents.json"
        self.model_file = "jarvis_brain_model.pkl"
        self.words_file = "words.pkl"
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
        
        # Check if model exists, otherwise train it
        if os.path.exists(self.model_file) and os.path.exists(self.words_file) and os.path.exists(self.classes_file):
            self.load_model()
            print("JARVIS Brain loaded from existing model!")
        else:
            # Create default intents file if it doesn't exist
            if not os.path.exists(self.intents_file):
                self.create_default_intents()
            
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
                    "patterns": ["Hi", "Hey", "Hello", "Good day", "Greetings", "What's up", "How are you"],
                    "responses": ["Hello! How can I help you today?", "Hi there! What can I do for you?", "Greetings! How may I assist you?"]
                },
                {
                    "tag": "goodbye",
                    "patterns": ["Bye", "See you later", "Goodbye", "I'm leaving", "Have a good day", "cya"],
                    "responses": ["Goodbye!", "See you later!", "Have a great day!"]
                },
                {
                    "tag": "thanks",
                    "patterns": ["Thanks", "Thank you", "That's helpful", "Thanks for the help", "I appreciate it"],
                    "responses": ["You're welcome!", "Happy to help!", "Anytime!", "My pleasure!"]
                },
                {
                    "tag": "about",
                    "patterns": ["Who are you", "What are you", "Tell me about yourself", "What is your name"],
                    "responses": ["I am JARVIS, your AI assistant.", "I'm JARVIS, designed to help you with various tasks.", "My name is JARVIS, I'm here to assist you."]
                },
                {
                    "tag": "help",
                    "patterns": ["Help", "I need help", "Can you help me", "What can you do", "How do you work"],
                    "responses": ["I can help with various tasks like searching information, controlling your computer, and answering questions. Just tell me what you need!"]
                },
                {
                    "tag": "weather",
                    "patterns": ["What's the weather", "How's the weather today", "Is it going to rain", "Temperature today"],
                    "responses": ["I can check the weather for you. Please specify a location."]
                },
                {
                    "tag": "joke",
                    "patterns": ["Tell me a joke", "Say something funny", "Make me laugh", "Do you know any jokes"],
                    "responses": [
                        "Why don't scientists trust atoms? Because they make up everything!",
                        "What do you call a fake noodle? An impasta!",
                        "Why did the scarecrow win an award? Because he was outstanding in his field!",
                        "I told my wife she was drawing her eyebrows too high. She looked surprised!"
                    ]
                },
                {
                    "tag": "time",
                    "patterns": ["What time is it", "What's the time", "Tell me the time", "Current time"],
                    "responses": ["I can tell you the current time. It's {time}."]
                },
                {
                    "tag": "date",
                    "patterns": ["What's today's date", "What day is it", "Tell me the date", "Current date"],
                    "responses": ["Today is {date}."]
                },
                {
                    "tag": "capabilities",
                    "patterns": ["What can you do", "List your features", "What are your capabilities", "How can you help me"],
                    "responses": ["I can perform various tasks like searching the web, playing music, telling jokes, providing information, controlling your computer, and much more. Just ask!"]
                },
                {
                    "tag": "fallback",
                    "patterns": [],
                    "responses": ["I'm not sure I understand. Could you rephrase that?", "I don't have an answer for that yet.", "I'm still learning about that topic."]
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
        
        words = []
        classes = []
        documents = []
        ignore_letters = ['?', '!', '.', ',']
        
        # Process patterns and create training data
        for intent in intents['intents']:
            for pattern in intent['patterns']:
                word_list = nltk.word_tokenize(pattern)
                words.extend(word_list)
                documents.append((word_list, intent['tag']))
                if intent['tag'] not in classes:
                    classes.append(intent['tag'])
        
        # Lemmatize words
        words = [self.lemmatizer.lemmatize(word.lower()) for word in words if word not in ignore_letters]
        words = sorted(list(set(words)))
        classes = sorted(list(set(classes)))
        
        # Save words and classes
        with open(self.words_file, 'wb') as f:
            pickle.dump(words, f)
        
        with open(self.classes_file, 'wb') as f:
            pickle.dump(classes, f)
        
        # Create training data
        training = []
        output_empty = [0] * len(classes)
        
        for document in documents:
            bag = []
            word_patterns = document[0]
            word_patterns = [self.lemmatizer.lemmatize(word.lower()) for word in word_patterns]
            
            for word in words:
                bag.append(1) if word in word_patterns else bag.append(0)
            
            output_row = list(output_empty)
            output_row[classes.index(document[1])] = 1
            
            training.append([bag, output_row])
        
        # Shuffle training data
        random.shuffle(training)
        
        # Convert to numpy arrays
        train_x = np.array([item[0] for item in training])
        train_y = np.array([item[1] for item in training])
        
        # Create and train the model
        model = MLPClassifier(hidden_layer_sizes=(128, 64), activation='relu', max_iter=1000)
        model.fit(train_x, train_y)
        
        # Save the model
        with open(self.model_file, 'wb') as f:
            pickle.dump(model, f)
    
    def load_model(self):
        """Load the trained model and data"""
        with open(self.words_file, 'rb') as f:
            self.words = pickle.load(f)
        
        with open(self.classes_file, 'rb') as f:
            self.classes = pickle.load(f)
        
        with open(self.model_file, 'rb') as f:
            self.model = pickle.load(f)
        
        # Load intents
        with open(self.intents_file, 'r') as f:
            self.intents = json.load(f)
    
    def _bag_of_words(self, sentence):
        """Convert a sentence to a bag of words"""
        sentence_words = nltk.word_tokenize(sentence)
        sentence_words = [self.lemmatizer.lemmatize(word.lower()) for word in sentence_words]
        
        bag = [0] * len(self.words)
        for w in sentence_words:
            for i, word in enumerate(self.words):
                if word == w:
                    bag[i] = 1
        
        return np.array(bag)
    
    def _predict_class(self, sentence):
        """Predict the class of a sentence"""
        bow = self._bag_of_words(sentence)
        
        # Reshape for single prediction
        if len(bow.shape) == 1:
            bow = bow.reshape(1, -1)
        
        # Get prediction
        res = self.model.predict_proba(bow)[0]
        ERROR_THRESHOLD = 0.25
        results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
        
        # Sort by probability
        results.sort(key=lambda x: x[1], reverse=True)
        
        return_list = []
        for r in results:
            return_list.append({'intent': self.classes[r[0]], 'probability': str(r[1])})
        
        return return_list
    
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
            current_time = datetime.datetime.now().strftime("%H:%M")
            result = result.replace('{time}', current_time)
        
        if '{date}' in result:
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
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            
            # Save conversation history periodically (every 5 conversations)
            if len(self.conversation_history) % 5 == 0:
                self.save_conversation_history()
            
            return response
        except Exception as e:
            print(f"Error in neural processing: {e}")
            return f"I encountered an error while processing your request. {str(e)}"
    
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