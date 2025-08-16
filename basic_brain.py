import os
import random
import json
import datetime
import webbrowser
import re
import string
import requests
from urllib.parse import quote_plus
from collections import Counter
import math

# Try to import NLTK, install if not present
try:
    import nltk
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords
except ImportError:
    import subprocess
    import sys
    print("NLTK not found. Installing NLTK...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "nltk"])
    import nltk
    from nltk.tokenize import word_tokenize
    from nltk.corpus import stopwords

class JarvisAdvancedBrain:
    """Advanced brain implementation that uses NLP techniques without requiring external API"""
    def __init__(self):
        # Word embedding dimensions
        self.embedding_size = 25
        
        # Initialize random word embeddings for common words
        self.word_embeddings = {}
        self.initialize_embeddings()
        
        # Training data for transfer learning
        self.training_data = []
        self.trained = False
    
    def initialize_embeddings(self):
        """Initialize simple word embeddings"""
        # Generate a seed dictionary of common words with random embeddings
        common_words = [
            # Question words
            "what", "who", "where", "when", "why", "how", 
            # Common verbs
            "is", "are", "do", "does", "can", "will", "would", "should", "could",
            # Common nouns
            "time", "weather", "day", "night", "today", "tomorrow", "person", "thing",
            # Common adjectives
            "good", "bad", "hot", "cold", "new", "old", "first", "last",
            # Technology terms
            "computer", "internet", "phone", "app", "website", "software", "hardware",
            # Weather terms
            "rain", "sun", "cloud", "wind", "storm", "snow", "temperature", "humidity",
            # Time terms
            "hour", "minute", "second", "morning", "afternoon", "evening", "night"
        ]
        
        # Create semi-meaningful embeddings
        categories = {
            "question": ["what", "who", "where", "when", "why", "how"],
            "verb": ["is", "are", "do", "does", "can", "will", "would", "should", "could"],
            "time": ["time", "hour", "minute", "second", "morning", "afternoon", "evening", "night", "today", "tomorrow"],
            "weather": ["weather", "rain", "sun", "cloud", "wind", "storm", "snow", "temperature", "humidity", "hot", "cold"],
            "tech": ["computer", "internet", "phone", "app", "website", "software", "hardware"]
        }
        
        # Create random embeddings but make similar words have similar vectors
        random.seed(42)  # For reproducibility
        
        # First create category prototype vectors
        category_vectors = {}
        for category in categories:
            category_vectors[category] = [random.uniform(-1, 1) for _ in range(self.embedding_size)]
        
        # Create word embeddings based on their categories with some randomness
        for word in common_words:
            # Find which category the word belongs to
            word_category = next((cat for cat, words in categories.items() if word in words), None)
            
            if word_category:
                # Base embedding on category prototype
                base_vector = category_vectors[word_category]
                # Add some noise
                noise = [random.uniform(-0.3, 0.3) for _ in range(self.embedding_size)]
                self.word_embeddings[word] = [base + n for base, n in zip(base_vector, noise)]
            else:
                # Completely random for words not in categories
                self.word_embeddings[word] = [random.uniform(-1, 1) for _ in range(self.embedding_size)]
    
    def get_word_embedding(self, word):
        """Get embedding for a word, generating one if it doesn't exist"""
        word = word.lower()
        if word in self.word_embeddings:
            return self.word_embeddings[word]
        else:
            # For unknown words, try to generate an embedding based on character n-grams
            embedding = [0.0] * self.embedding_size
            
            # Use character level features for unknown words
            for i in range(len(word) - 1):
                bigram = word[i:i+2]
                # Simple hashing function to map character bigrams to embedding dimensions
                dim = sum(ord(c) for c in bigram) % self.embedding_size
                embedding[dim] += 0.1
            
            # Normalize
            norm = math.sqrt(sum(e*e for e in embedding))
            if norm > 0:
                embedding = [e/norm for e in embedding]
            
            # Cache for future use
            self.word_embeddings[word] = embedding
            return embedding
    
    def get_text_embedding(self, text):
        """Convert text to an embedding by averaging word embeddings"""
        words = text.lower().split()
        if not words:
            return [0.0] * self.embedding_size
        
        # Get embeddings for each word
        embeddings = [self.get_word_embedding(word) for word in words]
        
        # Average the embeddings
        avg_embedding = [0.0] * self.embedding_size
        for emb in embeddings:
            for i in range(self.embedding_size):
                avg_embedding[i] += emb[i]
        
        # Divide by number of words to get average
        avg_embedding = [e/len(words) for e in avg_embedding]
        
        return avg_embedding
    
    def cosine_similarity(self, vec1, vec2):
        """Calculate cosine similarity between two vectors"""
        dot_product = sum(a*b for a, b in zip(vec1, vec2))
        norm1 = math.sqrt(sum(a*a for a in vec1))
        norm2 = math.sqrt(sum(b*b for b in vec2))
        
        if norm1 == 0 or norm2 == 0:
            return 0
        
        return dot_product / (norm1 * norm2)
    
    def find_closest_intent(self, query, intents, threshold=0.6):
        """Find the closest intent using semantic similarity"""
        query_embedding = self.get_text_embedding(query)
        best_score = 0
        best_intent = None
        
        for intent in intents:
            # Check patterns
            for pattern in intent["patterns"]:
                pattern_embedding = self.get_text_embedding(pattern)
                similarity = self.cosine_similarity(query_embedding, pattern_embedding)
                
                if similarity > best_score:
                    best_score = similarity
                    best_intent = intent["tag"]
        
        if best_score >= threshold:
            return best_intent, best_score
        else:
            return None, best_score
    
    def add_training_example(self, text, intent):
        """Add a training example to improve text understanding"""
        self.training_data.append({
            "text": text,
            "intent": intent,
            "embedding": self.get_text_embedding(text)
        })
        self.trained = False  # Mark for retraining
    
    def analyze_sentiment(self, text):
        """Simple sentiment analysis based on keyword matching"""
        text = text.lower()
        
        positive_words = ["good", "great", "excellent", "amazing", "wonderful", "happy", "love", "like", "best", "nice", "positive"]
        negative_words = ["bad", "terrible", "awful", "horrible", "sad", "hate", "dislike", "worst", "negative"]
        
        positive_score = sum(1 for word in positive_words if word in text)
        negative_score = sum(1 for word in negative_words if word in text)
        
        if positive_score > negative_score:
            return "positive"
        elif negative_score > positive_score:
            return "negative"
        else:
            return "neutral"
    
    def extract_entities(self, text):
        """Extract simple entities like locations, times, etc."""
        entities = {}
        
        # Location entities (cities, countries)
        location_match = re.search(r"in ([A-Z][a-z]+(?: [A-Z][a-z]+)*)", text)
        if location_match:
            entities["location"] = location_match.group(1)
        
        # Time entities
        time_match = re.search(r"at (\d{1,2}(?::\d{2})?(?: ?[ap]m)?)", text, re.IGNORECASE)
        if time_match:
            entities["time"] = time_match.group(1)
        
        # Date entities
        date_match = re.search(r"on ([A-Z][a-z]+day|tomorrow|yesterday)", text)
        if date_match:
            entities["date"] = date_match.group(1)
        
        return entities
    
    def suggest_response(self, query, context=None):
        """Generate a response suggestion based on the query and context"""
        # Extract entities
        entities = self.extract_entities(query)
        
        # Analyze intent
        intent_guess = ""
        
        # Check for question patterns
        if re.search(r"^(what|who|where|when|why|how|is|are|can|do|does)", query.lower()):
            intent_guess = "question"
        
        # Check for commands
        elif re.search(r"^(show|find|search|open|play|get|tell|give)", query.lower()):
            intent_guess = "command"
        
        # Check for greetings
        elif any(word in query.lower() for word in ["hello", "hi", "hey", "greetings"]):
            intent_guess = "greeting"
            return "Hello! How can I help you today?"
        
        # Check for weather questions
        if any(word in query.lower() for word in ["weather", "temperature", "hot", "cold", "rain", "sunny"]):
            intent_guess = "weather"
            location = entities.get("location", "your area")
            return f"The weather in {location} is currently [weather data]. Would you like more details?"
        
        # Check for time questions
        if any(word in query.lower() for word in ["time", "hour", "minute", "clock"]):
            intent_guess = "time"
            current_time = datetime.datetime.now().strftime("%H:%M")
            return f"The current time is {current_time}."
        
        # Check for YouTube related queries
        if any(word in query.lower() for word in ["youtube", "video", "watch", "channel"]):
            intent_guess = "youtube"
            search_term = query.lower().replace("youtube", "").replace("search", "").replace("for", "").strip()
            return f"I can search YouTube for '{search_term}' for you."
        
        # Default response for unknown intents
        return "I understand you're asking about something, but I need more information to help properly. Could you provide more details?"

class JarvisBrain:
    def __init__(self):
        """Initialize JARVIS brain with local AI capabilities"""
        self.intents_file = "intents.json"
        self.conversation_history_file = "conversation_history.json"
        self.conversation_history = []
        self.youtube_base_url = "https://www.youtube.com"
        self.last_query = ""  # Store the last query for context
        self.context = None  # Store the current conversation context
        self.context_memory = []  # Keep track of recent contexts
        self.entity_memory = {}  # Remember entities mentioned in conversation
        self.is_enabled = True  # Whether the brain is enabled
        
        # Initialize the advanced brain
        self.advanced_brain = JarvisAdvancedBrain()
        
        # Ensure NLTK data is available
        self._setup_nltk()
        
        self.question_words = {"what", "who", "where", "when", "why", "how", "is", "can", "could", "would", "will", "should", "do", "does", "are", "did", "tell"}
        self.stop_words = set(stopwords.words('english'))
        
        self.typo_corrections = {
            "weeathere": "weather",
            "wether": "weather",
            "whats the wether": "what's the weather",
            "hows the wether": "how's the weather",
            "temprature": "temperature",
            "tempature": "temperature",
            "temperture": "temperature",
            "yt": "youtube",
            "u tube": "youtube",
            "youtub": "youtube",
            "yutube": "youtube",
            "gud": "good",
            "gm": "good morning",
            "gud morning": "good morning",
            "nite": "night",
            "gud night": "good night",
            "tell me abou": "tell me about",
            "tell me abt": "tell me about",
            "doesnt": "doesn't",
            "cant": "can't",
            "dont": "don't",
            "didnt": "didn't",
            "whats": "what's",
            "whos": "who's",
            "hows": "how's",
            "isnt": "isn't",
            "arent": "aren't"
        }
        
        # Entity recognition patterns
        self.entity_patterns = {
            "weather": [
                r"(weather|temperature|forecast|rain|sunny|cloudy|hot|cold|humid|snow|storm)",
                r"(degrees|celsius|fahrenheit)"
            ],
            "time": [
                r"(time|clock|hour|minute|second|today|tomorrow|yesterday)",
                r"(morning|afternoon|evening|night|day|date)"
            ],
            "location": [
                r"(where|location|place|city|country|address|map)",
                r"(near|nearby|around|close to)"
            ],
            "youtube": [
                r"(youtube|video|channel|watch|stream|trending)",
                r"(subscribe|playlist|viral)"
            ]
        }
        
        self.synonym_map = {
            "weather": ["temperature", "climate", "forecast", "rainy", "sunny", "hot", "cold", "humidity", "warm", "cool", "stormy", "snowy"],
            "time": ["hour", "minute", "second", "clock", "oclock", "o'clock"],
            "youtube": ["video", "videos", "clip", "channel", "stream", "watch", "tube"],
            "joke": ["funny", "humor", "laugh", "comedy", "hilarious", "pun"],
            "greeting": ["hello", "hi", "hey", "morning", "evening", "afternoon", "howdy", "sup", "yo"],
            "goodbye": ["bye", "cya", "farewell", "see you", "later", "take care", "night"],
            "thank": ["thanks", "appreciate", "grateful", "thank you", "thx", "thankyou"],
            "music": ["song", "play", "track", "album", "artist", "playlist", "spotify", "band"],
            "schedule": ["appointment", "meeting", "calendar", "event", "remind", "reminder", "schedule"],
            "search": ["find", "look", "lookup", "search for", "google", "information", "info"]
        }
        
        # Load conversation history if it exists
        if os.path.exists(self.conversation_history_file):
            try:
                with open(self.conversation_history_file, 'r') as f:
                    self.conversation_history = json.load(f)
                print(f"Loaded {len(self.conversation_history)} previous conversations")
            except:
                self.conversation_history = []
        
        # Load or create intents
        if os.path.exists(self.intents_file):
            try:
                with open(self.intents_file, 'r') as f:
                    self.intents = json.load(f)
                print(f"Loaded {len(self.intents['intents'])} intents")
            except:
                self.create_default_intents()
        else:
            self.create_default_intents()
        
        print("Basic JARVIS Brain initialized successfully!")
    
    def _setup_nltk(self):
        """Ensure NLTK data is downloaded"""
        try:
            # Try to use the punkt tokenizer
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            print("Downloading NLTK punkt tokenizer...")
            nltk.download('punkt', quiet=True)
        
        try:
            # Try to use stopwords
            nltk.data.find('corpora/stopwords')
        except LookupError:
            print("Downloading NLTK stopwords...")
            nltk.download('stopwords', quiet=True)
            
        print("NLTK setup complete.")
        
        # Initialize stopwords after ensuring they're downloaded
        try:
            self.stop_words = set(stopwords.words('english'))
        except:
            print("Warning: Could not load stopwords, using empty set")
            self.stop_words = set()
    
    def create_default_intents(self):
        """Create a default intents file if none exists"""
        default_intents = {
            "intents": [
                {
                    "tag": "greeting",
                    "patterns": [
                        "hello", "hi", "hey", "good morning", "good evening",
                        "what's up", "howdy", "greetings", "hello jarvis", 
                        "hey jarvis", "hi jarvis", "wake up", "you there",
                        "anyone home", "hello there", "hey there", "hi there"
                    ],
                    "responses": [
                        "Hello! How can I help you today?",
                        "Hi there! What can I do for you?",
                        "Hey! How can I assist you?",
                        "Greetings! How may I be of service?",
                        "I'm here. What do you need?"
                    ]
                },
                {
                    "tag": "weather",
                    "patterns": [
                        "what's the weather", "weather forecast", "is it going to rain",
                        "temperature today", "will it be sunny", "weather report",
                        "how hot is it", "how cold is it", "is it raining", "is it snowing",
                        "weather like today", "it's hot today", "it's cold today", "it's raining",
                        "check weather", "what's it like outside", "do I need a jacket",
                        "do I need an umbrella", "weather in", "it feels hot", "it feels cold",
                        "freezing today", "too hot outside", "too cold outside", "nice weather",
                        "bad weather", "humid today", "windy today", "stormy weather", "sunny day"
                    ],
                    "responses": [
                        "I'll check the current weather for you.",
                        "Let me get the weather information for you.",
                        "I'll look up the weather forecast.",
                        "Let me see what the weather is like."
                    ]
                },
                {
                    "tag": "joke",
                    "patterns": [
                        "tell me a joke", "say something funny", "make me laugh", "do you know any jokes",
                        "tell a joke", "joke please", "got any jokes", "share a joke", "i want to laugh"
                    ],
                    "responses": [
                        "Why don't scientists trust atoms? Because they make up everything!",
                        "What did the ocean say to the beach? Nothing, it just waved.",
                        "Why did the scarecrow win an award? Because he was outstanding in his field!",
                        "I'm reading a book about anti-gravity. It's impossible to put down!",
                        "Why couldn't the bicycle stand up by itself? It was two tired.",
                        "How does a penguin build its house? Igloos it together!",
                        "Why did the computer go to the doctor? Because it had a virus!",
                        "What do you call fake spaghetti? An impasta!",
                        "How do you organize a space party? You planet!",
                        "I would tell you a chemistry joke, but I know I wouldn't get a reaction."
                    ]
                },
                {
                    "tag": "thanks",
                    "patterns": [
                        "thanks", "thank you", "appreciate it", "thanks a lot", "thank you so much",
                        "thanks for the help", "great thanks", "thanks jarvis", "thx", "ty"
                    ],
                    "responses": [
                        "You're welcome!",
                        "Happy to help!",
                        "Anytime!",
                        "No problem at all.",
                        "My pleasure."
                    ]
                },
                {
                    "tag": "time",
                    "patterns": [
                        "what's the time", "what time is it", "tell me the time", "current time",
                        "do you have the time", "time check", "check time", "what's the hour",
                        "what time is it now", "got the time"
                    ],
                    "responses": [
                        "The current time is {time}.",
                        "It's currently {time}.",
                        "Right now it's {time}.",
                        "The time is {time}."
                    ]
                },
                {
                    "tag": "date",
                    "patterns": [
                        "what's the date", "what day is it", "what's today's date", "today's date",
                        "what date is it", "tell me the date", "current date", "what date is today",
                        "what's the date today", "date check"
                    ],
                    "responses": [
                        "Today is {date}.",
                        "The date today is {date}.",
                        "It's {date} today.",
                        "The current date is {date}."
                    ]
                },
                {
                    "tag": "capabilities",
                    "patterns": [
                        "what can you do", "help", "features", "what are your functions",
                        "how can you help me", "tell me what you can do", "what are your capabilities",
                        "show commands", "commands", "options", "skills", "abilities", "functions"
                    ],
                    "responses": [
                        "I can help with weather, time, jokes, YouTube searches, and answering questions on various topics. What would you like to know?",
                        "My capabilities include providing weather updates, telling time, searching YouTube, sharing jokes, and answering questions about various topics.",
                        "I'm here to assist with weather forecasts, time information, YouTube searches, entertainment, and knowledge on many subjects.",
                        "I can provide information, entertainment, and assistance with tasks like checking weather, time, and searching content."
                    ]
                },
                {
                    "tag": "identity",
                    "patterns": [
                        "who are you", "what are you", "what's your name", "tell me about yourself",
                        "introduce yourself", "your identity", "are you human", "are you a bot",
                        "are you real", "are you ai", "are you jarvis"
                    ],
                    "responses": [
                        "I'm JARVIS, your personal AI assistant. I'm here to help you with information and tasks.",
                        "I'm JARVIS, an AI assistant designed to make your life easier by providing information and assistance.",
                        "My name is JARVIS. I'm an AI assistant created to help you with various tasks and questions.",
                        "I am JARVIS, an AI designed to assist you. Think of me as your helpful digital companion."
                    ]
                },
                {
                    "tag": "youtube_search",
                    "patterns": [
                        "search youtube for", "find videos about", "youtube search", 
                        "look up videos on", "find youtube videos", "search videos for",
                        "youtube videos about", "find me videos on", "search youtube",
                        "youtube tutorial on", "youtube guide for"
                    ],
                    "responses": [
                        "I'll search YouTube for that content.",
                        "Let me find those videos for you on YouTube.",
                        "Searching YouTube for relevant videos.",
                        "I'll look up those videos on YouTube right away."
                    ]
                },
                {
                    "tag": "youtube_channel",
                    "patterns": [
                        "open youtube channel", "go to channel", "find youtube channel",
                        "take me to channel", "show me channel", "youtube channel for",
                        "channel of", "find channel", "open channel"
                    ],
                    "responses": [
                        "I'll take you to that YouTube channel.",
                        "Opening the YouTube channel now.",
                        "Let me find that channel for you.",
                        "I'll navigate to that YouTube channel."
                    ]
                },
                {
                    "tag": "youtube_trending",
                    "patterns": [
                        "show trending videos", "what's trending on youtube", 
                        "popular youtube videos", "trending on youtube",
                        "youtube trends", "viral videos", "top youtube videos"
                    ],
                    "responses": [
                        "I'll show you what's trending on YouTube.",
                        "Opening YouTube's trending page.",
                        "Let's see what videos are popular right now.",
                        "I'll take you to the trending videos section."
                    ]
                },
                {
                    "tag": "knowledge_finance",
                    "patterns": [
                        "explain investing", "what is stock market", "financial advice",
                        "how to save money", "investment strategies", "cryptocurrency",
                        "personal finance", "budgeting tips", "financial planning",
                        "money management", "explain bitcoin"
                    ],
                    "responses": [
                        "Finance is about managing money and investments. What specific aspect would you like to learn about?",
                        "I can help explain various financial concepts. What area interests you?",
                        "Financial knowledge is crucial for good money management. What would you like to know?",
                        "There are many aspects to personal finance and investing. What topic shall we explore?",
                        "Note: While I can provide general financial information, please consult financial advisors for specific investment advice."
                    ]
                },
                {
                    "tag": "knowledge_languages",
                    "patterns": [
                        "teach me a language", "how to learn", "language learning",
                        "translate to", "what does this mean in", "how to say",
                        "language practice", "pronunciation help", "grammar rules",
                        "vocabulary in", "common phrases"
                    ],
                    "responses": [
                        "Language learning is an exciting journey. Which language would you like to explore?",
                        "I can help with basic language learning. What language interests you?",
                        "Learning a new language opens up new perspectives. Which language would you like to start with?",
                        "I can assist with language basics. What specific aspect would you like to learn?"
                    ]
                },
                {
                    "tag": "knowledge_tech",
                    "patterns": [
                        "tell me about technology", "explain programming", "what is coding", 
                        "how does the internet work", "what is artificial intelligence",
                        "what is machine learning", "explain blockchain", "what is cloud computing",
                        "what are programming languages", "how do computers work"
                    ],
                    "responses": [
                        "Technology is a vast field that encompasses computers, software, and digital innovations. What specific aspect would you like to learn about?",
                        "Programming is the art of giving instructions to computers. It involves writing code in various languages to solve problems and create applications.",
                        "The internet is a global network of connected computers that communicate using standardized protocols. Would you like to know more about a specific aspect?",
                        "Artificial Intelligence is the simulation of human intelligence by machines. It includes areas like machine learning, natural language processing, and computer vision.",
                        "I'd be happy to explain any specific technology topic in detail. What would you like to know more about?"
                    ]
                },
                {
                    "tag": "knowledge_science",
                    "patterns": [
                        "explain science", "what is physics", "tell me about chemistry",
                        "what is biology", "how does gravity work", "what are atoms",
                        "explain evolution", "what is quantum mechanics", "tell me about space",
                        "what are black holes", "how do stars form"
                    ],
                    "responses": [
                        "Science is the systematic study of the natural world. Would you like to learn about a specific field?",
                        "Physics deals with matter, energy, and the fundamental forces of nature. What aspect interests you?",
                        "Chemistry is the study of matter, its properties, and how it interacts. Would you like to know more about a particular topic?",
                        "Biology explores living organisms and their processes. What specific area would you like to learn about?",
                        "I can explain various scientific concepts in detail. What would you like to know more about?"
                    ]
                },
                {
                    "tag": "knowledge_history",
                    "patterns": [
                        "tell me about history", "what happened in", "historical events",
                        "ancient civilizations", "world war", "industrial revolution",
                        "important historical figures", "history of", "when did",
                        "who discovered", "historical facts"
                    ],
                    "responses": [
                        "History is a fascinating subject that helps us understand our past. What period or event interests you?",
                        "I can tell you about various historical events and figures. What would you like to learn about?",
                        "Historical knowledge helps us understand how we got to where we are today. Which aspect of history interests you?",
                        "There are many fascinating historical events and periods to explore. What specific area would you like to know about?",
                        "I'd be happy to share information about historical events, figures, or periods. What interests you?"
                    ]
                },
                {
                    "tag": "knowledge_health",
                    "patterns": [
                        "health tips", "how to stay healthy", "nutrition advice",
                        "exercise tips", "mental health", "healthy lifestyle",
                        "diet recommendations", "sleep better", "stress management",
                        "wellness tips", "healthy habits"
                    ],
                    "responses": [
                        "A healthy lifestyle includes balanced nutrition, regular exercise, and good sleep habits. What specific aspect would you like to learn about?",
                        "Mental and physical health are equally important. Would you like tips about a specific area of health?",
                        "There are many ways to maintain good health through diet, exercise, and lifestyle choices. What would you like to know more about?",
                        "I can provide general health and wellness information. What specific area interests you?",
                        "Note: While I can provide general health information, please consult healthcare professionals for medical advice."
                    ]
                },
                {
                    "tag": "knowledge_arts",
                    "patterns": [
                        "tell me about art", "what is music", "literature knowledge",
                        "famous paintings", "classical music", "art history",
                        "famous authors", "poetry", "artistic movements",
                        "cultural arts", "creative expression"
                    ],
                    "responses": [
                        "Art encompasses various forms of creative expression including visual arts, music, literature, and more. What interests you?",
                        "The arts have been central to human culture throughout history. Which aspect would you like to explore?",
                        "I can tell you about different art forms, movements, or artists. What would you like to learn about?",
                        "Art helps us express and understand human experience. What specific aspect of art interests you?",
                        "There's so much to explore in the world of arts and culture. What would you like to know more about?"
                    ]
                },
                {
                    "tag": "general_knowledge",
                    "patterns": [
                        "what is", "tell me about", "define", "explain", "what are",
                        "who is", "when was", "where is", "why is", "how do",
                        "give information on", "describe", "tell me the definition of"
                    ],
                    "responses": [
                        "I can provide information on many topics. Could you please be more specific about what you want to know?",
                        "I'd be happy to explain that. Could you specify exactly what you're asking about?",
                        "That's a broad question. Could you provide more details about what specific information you're looking for?",
                        "I'm designed to answer specific questions. Could you clarify what particular aspect you're interested in?",
                        "I need a bit more information to give you a helpful answer. What specifically would you like to know about that?"
                    ]
                },
                {
                    "tag": "knowledge_computers",
                    "patterns": [
                        "what is a computer", "how does a computer work", "computer parts",
                        "what is RAM", "what is a CPU", "what is a GPU", "what is storage",
                        "what is an operating system", "what is software", "what is hardware",
                        "explain computing", "computer basics", "what is a motherboard"
                    ],
                    "responses": [
                        "A computer is an electronic device that processes data according to instructions. The main components include the CPU (central processing unit), memory (RAM), storage devices, and input/output devices.",
                        "Computers work by executing instructions stored in memory. The CPU fetches, decodes, and executes these instructions while memory stores data temporarily and storage devices hold data permanently.",
                        "Computer hardware includes physical components like the CPU, RAM, hard drive, and motherboard, while software consists of programs and operating systems that run on the hardware.",
                        "Modern computers use binary code (0s and 1s) to represent and process all forms of data, from text to images to sound. This is handled by the CPU which performs calculations and logic operations."
                    ]
                },
                {
                    "tag": "knowledge_food",
                    "patterns": [
                        "what is healthy food", "nutrition facts", "balanced diet",
                        "what are proteins", "what are carbohydrates", "what are vitamins",
                        "food groups", "eating healthy", "diet tips", "cooking tips",
                        "popular cuisines", "what are superfoods", "food preparation"
                    ],
                    "responses": [
                        "A healthy diet consists of a balance of proteins, carbohydrates, fats, vitamins, and minerals. It should include plenty of fruits, vegetables, whole grains, lean proteins, and healthy fats.",
                        "Nutrition is the study of how food affects the body. Macronutrients (proteins, carbs, fats) provide energy, while micronutrients (vitamins and minerals) support bodily functions.",
                        "Different cuisines around the world offer unique flavors and cooking techniques. Popular examples include Italian, Chinese, Indian, Mexican, and French cuisine, each with distinctive ingredients and dishes.",
                        "Food preparation methods can significantly impact the nutritional value of meals. Steaming, grilling, and baking are generally healthier than frying or heavy processing."
                    ]
                },
                {
                    "tag": "knowledge_sports",
                    "patterns": [
                        "what is cricket", "how do you play cricket", "cricket rules", "cricket history",
                        "what is football", "how do you play football", "football rules",
                        "what is basketball", "how do you play basketball", "basketball rules",
                        "what is tennis", "how do you play tennis", "tennis rules",
                        "popular sports", "sports information", "Olympic games"
                    ],
                    "responses": [
                        "Cricket is a bat-and-ball game played between two teams of eleven players on a field with a 22-yard pitch in the center. It originated in England and is especially popular in Commonwealth countries.",
                        "Football (or soccer) is a team sport played with a spherical ball between two teams of 11 players. It's the world's most popular sport, played in over 200 countries.",
                        "Basketball is a team sport in which two teams of five players try to score points by throwing a ball through a hoop 10 feet high. It was invented by Dr. James Naismith in 1891.",
                        "Tennis is a racket sport played either individually or between two teams of two players each. It originated in England in the late 19th century as lawn tennis.",
                        "The Olympic Games are an international sports festival held every four years, alternating between Summer and Winter Games. They originated in ancient Greece and were revived in 1896."
                    ]
                },
                {
                    "tag": "knowledge_geography",
                    "patterns": [
                        "what is geography", "continents of the world", "oceans of the world",
                        "what is a map", "what is a country", "what is a city",
                        "largest countries", "largest cities", "capital cities",
                        "rivers and lakes", "mountains", "deserts",
                        "what is climate", "what is weather", "geographical features"
                    ],
                    "responses": [
                        "Geography is the study of Earth's landscapes, environments, places, and the relationships between people and their environments. It includes physical geography (natural features) and human geography (how people interact with the environment).",
                        "Earth has seven continents: Africa, Antarctica, Asia, Europe, North America, Oceania/Australia, and South America. The five major oceans are the Pacific, Atlantic, Indian, Southern, and Arctic Ocean.",
                        "Maps are symbolic representations of Earth's features. They show elements like countries, cities, bodies of water, mountains, and more, usually on a flat surface with various projections to represent the curved Earth.",
                        "Climate refers to long-term weather patterns in a region, while weather refers to short-term atmospheric conditions. Climate zones include tropical, dry, temperate, continental, and polar zones."
                    ]
                },
                {
                    "tag": "fallback",
                    "patterns": [],
                    "responses": [
                        "I'm not sure I understand. Could you phrase that differently?",
                        "I didn't quite catch that. Can you explain in another way?",
                        "I'm still learning and didn't understand your request. Could you try again with different wording?",
                        "I'm having trouble understanding what you need. Could you be more specific?",
                        "I don't have enough information to answer that properly. Could you provide more details?"
                    ]
                }
            ]
        }
        
        # Save the default intents
        with open(self.intents_file, 'w') as f:
            json.dump(default_intents, f, indent=4)
        
        self.intents = default_intents
        print("Created default intents file")
    
    def think(self, query):
        """Process a query and return a response using advanced NLP techniques"""
        if not self.is_enabled:
            return "I'm sorry, my brain is not enabled."
        
        try:
            # Apply typo corrections
            corrected_query = self._correct_typos(query)
            if corrected_query != query:
                print(f"Corrected '{query}' to '{corrected_query}'")
                query = corrected_query
                
            # Store the query for context
            self.last_query = query
            
            # Convert query to lowercase for case-insensitive matching
            query_lower = query.lower()
            
            # Log what we're processing
            print(f"Processing query: '{query_lower}'")
            
            # Check for special commands first
            if query_lower in ["exit", "quit", "goodbye", "bye"]:
                return "Goodbye! Have a nice day."
            
            # Try the advanced brain first
            try:
                # 1. First try semantic matching with intents
                intent_tag, confidence = self.advanced_brain.find_closest_intent(query, self.intents["intents"])
                print(f"Advanced brain intent detection: {intent_tag} with confidence {confidence:.2f}")
                
                if intent_tag and confidence > 0.65:
                    return self._get_response(intent_tag)
                
                # 2. If no high-confidence intent match, try generating a response
                advanced_response = self.advanced_brain.suggest_response(query, self.context)
                if advanced_response:
                    # Train the brain with this example
                    if intent_tag:
                        self.advanced_brain.add_training_example(query, intent_tag)
                    return advanced_response
            except Exception as e:
                print(f"Error in advanced brain processing: {str(e)}")
            
            # Fall back to regular processing
            # Extract question type if it's a question
            is_question = self._is_question(query)
            print(f"Is this a question? {is_question}")
            
            # Update context based on entity recognition
            self._update_context(query)
            print(f"Current context: {self.context}")
            
            # Direct time and date handling
            if "time" in query_lower and not any(word in query_lower for word in ["youtube", "video", "watch"]):
                current_time = datetime.datetime.now().strftime("%H:%M")
                return f"The current time is {current_time}."
            
            if "date" in query_lower and not any(word in query_lower for word in ["update", "youtube", "video"]):
                current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
                return f"Today is {current_date}."
            
            # Extract key concepts from the query
            query_concepts = self._extract_key_concepts(query)
            print(f"Key concepts: {query_concepts}")
            
            # Find the best matching intent
            intent_tag, confidence = self._find_best_intent(query)
            print(f"Best intent: {intent_tag} (confidence: {confidence:.2f})")
            
            # If we're highly confident or have context, use the intent
            if confidence > 0.3 or (self.context and self.context == intent_tag):
                if confidence > 0.1:  # Even with context, needs some relevance
                    response = self._get_response(intent_tag)
                    
                    # Save to conversation history
                    self._save_to_history(query, response, intent_tag, confidence)
                    
                    return response
            
            # If we have context but low confidence, try to maintain the conversation
            if self.context and confidence <= 0.3:
                # Try to use context-specific response
                contextual_response = self._generate_contextual_response(query)
                if contextual_response:
                    # Save to conversation history
                    self._save_to_history(query, contextual_response, self.context, confidence)
                    
                    return contextual_response
            
            # If it's clearly a question but we don't understand
            if is_question and confidence < 0.2:
                response = self._generate_clarification_request(query)
                
                # Save to conversation history
                self._save_to_history(query, response, "clarification", confidence)
                
                return response
            
            # Fall back to a generic response if no good match
            response = self._get_response("fallback")
            
            # Save to conversation history
            self._save_to_history(query, response, "fallback", confidence)
            
            return response
        
        except Exception as e:
            print(f"Error in brain processing: {str(e)}")
            return f"I encountered an error processing your request: {str(e)}"

    def _correct_typos(self, query):
        """Correct common typos in user queries"""
        query_lower = query.lower()
        
        # Check if the exact query matches a correction
        if query_lower in self.typo_corrections:
            return self.typo_corrections[query_lower]
        
        # Check if any part of the query contains a typo to correct
        for typo, correction in self.typo_corrections.items():
            if typo in query_lower:
                return query.lower().replace(typo, correction)
        
        return query
    
    def _find_best_intent(self, query):
        """Find the best matching intent for a query"""
        best_match = "fallback"
        highest_score = 0.0
        
        # Get key concepts
        query_concepts = self._extract_key_concepts(query)
        
        # Add extra weight to the first few words but don't overweight them
        query_start = " ".join(query.lower().split()[:3])
        query_words = set(query.lower().split())
        
        # Split queries like "what is X" into pattern and subject parts
        is_question_about = False
        subject = ""
        if query.lower().startswith("what is ") or query.lower().startswith("who is ") or query.lower().startswith("where is "):
            is_question_about = True
            parts = query.lower().split(" ", 2)  # Split into 3 parts: "what", "is", and the rest
            if len(parts) > 2:
                subject = parts[2]  # The subject is everything after "what is "
        
        for intent in self.intents["intents"]:
            tag = intent["tag"]
            patterns = intent["patterns"]
            
            # Calculate pattern match score
            pattern_score = self._calculate_match_score(query, patterns)
            
            # Calculate concept match score
            concept_score = 0.0
            tag_synonyms = self.synonym_map.get(tag, [tag])
            
            for concept in query_concepts:
                if concept == tag or concept in tag_synonyms:
                    concept_score += 0.3  # Direct concept match with intent
                
                # Check each pattern for this concept
                for pattern in patterns:
                    pattern_concepts = self._extract_key_concepts(pattern)
                    if concept in pattern_concepts:
                        concept_score += 0.15  # Concept match with pattern
            
            # If this is a "what is X" type question, look for subject match in patterns
            if is_question_about and subject:
                subject_match_score = 0.0
                for pattern in patterns:
                    # Check if the pattern contains the subject or if subject is strongly related to intent
                    if subject in pattern.lower():
                        subject_match_score = 0.8  # Strong match if subject appears in pattern
                        break
                    
                    # Check if any part of subject is relevant
                    subject_words = subject.split()
                    if any(word in pattern.lower() for word in subject_words):
                        subject_match_score = max(subject_match_score, 0.4)
                
                # Add subject match score with high weight for "what is X" queries
                pattern_score = max(pattern_score, subject_match_score)
            
            # Check start of query for intent match (with reduced weight)
            start_score = 0.0
            if any(tag_word in query_start for tag_word in [tag] + tag_synonyms):
                start_score = 0.1  # Reduced from 0.2 to prevent overmatching on starts
            
            # Calculate if query is similar to a known pattern
            similarity_score = 0.0
            exact_match_score = 0.0
            
            for pattern in patterns:
                # Check for exact matches (higher weight)
                if query.lower() == pattern.lower():
                    exact_match_score = 1.0  # Perfect match
                    break
                
                # If query is substring of pattern or vice versa
                if query.lower() in pattern.lower() or pattern.lower() in query.lower():
                    pattern_words = set(pattern.lower().split())
                    common_ratio = len(pattern_words.intersection(query_words)) / max(len(pattern_words), len(query_words))
                    similarity_score = max(similarity_score, common_ratio * 0.3)
            
            # Consider context for score
            context_score = 0.0
            if self.context and self.context == tag:
                context_score = 0.1
            
            # Combine all scores with weights
            total_score = (pattern_score * 0.35 + 
                         concept_score * 0.25 + 
                         start_score * 0.05 +  # Reduced weight for start matching
                         similarity_score * 0.15 + 
                         context_score * 0.1 +
                         exact_match_score * 0.1)  # Added weight for exact matching
            
            # Debug info for high-scoring matches
            if total_score > 0.4:
                print(f"Intent: {tag}, Score: {total_score:.2f}, Pattern: {pattern_score:.2f}, Concept: {concept_score:.2f}")
            
            # Update best match if this is better
            if total_score > highest_score:
                highest_score = total_score
                best_match = tag
        
        # If no good match found, return fallback
        if highest_score < 0.2:  # Threshold for a good match
            return "fallback", 0.0
        
        return best_match, highest_score
    
    def _calculate_match_score(self, query, patterns):
        """Calculate how well a query matches a set of patterns"""
        query = query.lower()
        query_words = set(query.split())
        
        # Initialize best score
        best_score = 0
        
        for pattern in patterns:
            pattern = pattern.lower()
            pattern_words = set(pattern.split())
            
            # Calculate word overlap score
            common_words = query_words.intersection(pattern_words)
            word_score = len(common_words) / max(len(query_words), len(pattern_words)) if max(len(query_words), len(pattern_words)) > 0 else 0
            
            # Calculate sequence matching score
            sequence_score = 0
            if query in pattern or pattern in query:
                sequence_score = 0.5
            
            # Calculate word order similarity
            order_score = 0
            query_list = query.split()
            pattern_list = pattern.split()
            for i in range(len(query_list)):
                if i < len(pattern_list) and query_list[i] == pattern_list[i]:
                    order_score += 0.1
            
            # Calculate edit distance similarity
            edit_score = 1 - (self._levenshtein_distance(query, pattern) / max(len(query), len(pattern))) if max(len(query), len(pattern)) > 0 else 0
            
            # Combine scores with weights
            total_score = (word_score * 0.4 + 
                         sequence_score * 0.3 + 
                         order_score * 0.2 + 
                         edit_score * 0.1)
            
            # Update best score if this is better
            best_score = max(best_score, total_score)
        
        return best_score
    
    def _levenshtein_distance(self, s1, s2):
        """Calculate the Levenshtein distance between two strings"""
        if len(s1) < len(s2):
            return self._levenshtein_distance(s2, s1)
        
        if len(s2) == 0:
            return len(s1)
        
        previous_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            current_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = previous_row[j + 1] + 1
                deletions = current_row[j] + 1
                substitutions = previous_row[j] + (c1 != c2)
                current_row.append(min(insertions, deletions, substitutions))
            previous_row = current_row
        
        return previous_row[-1]
    
    def _get_response(self, intent_tag):
        """Get a response for an intent"""
        # Find the intent
        for intent in self.intents["intents"]:
            if intent["tag"] == intent_tag:
                # Handle YouTube-specific intents
                if intent["tag"] == "youtube_search":
                    query = self._extract_search_query(self.last_query)
                    return self.open_youtube_search(query)
                elif intent["tag"] == "youtube_channel":
                    channel = self._extract_channel_name(self.last_query)
                    return self.open_youtube_channel(channel)
                elif intent["tag"] == "youtube_trending":
                    return self.open_youtube_trending()
                
                # Handle regular responses
                response = random.choice(intent["responses"])
                
                # Handle special responses
                if '{time}' in response:
                    current_time = datetime.datetime.now().strftime("%H:%M")
                    response = response.replace('{time}', current_time)
                
                if '{date}' in response:
                    current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
                    response = response.replace('{date}', current_date)
                
                return response
        
        # If intent not found, return a fallback response
        for intent in self.intents["intents"]:
            if intent["tag"] == "fallback":
                return random.choice(intent["responses"])
        
        # If even fallback not found, return a default response
        return "I'm not sure how to respond to that."
    
    def _update_context(self, query):
        """Update the conversation context based on entity recognition"""
        query_lower = query.lower()
        
        # Extract potential entities from query
        potential_entities = self._extract_entities(query)
        
        # Update entity memory with any new entities
        for entity_type, values in potential_entities.items():
            if entity_type not in self.entity_memory:
                self.entity_memory[entity_type] = set()
            for value in values:
                self.entity_memory[entity_type].add(value)
        
        # Check for entities in the query
        detected_entities = {}
        for entity_type, patterns in self.entity_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    if entity_type in detected_entities:
                        detected_entities[entity_type] += 1
                    else:
                        detected_entities[entity_type] = 1
        
        # Find the most prominent entity
        if detected_entities:
            prominent_entity = max(detected_entities.items(), key=lambda x: x[1])[0]
            
            # Map entity to intent
            entity_to_intent = {
                "weather": "weather",
                "time": "time",
                "location": "location",
                "youtube": "youtube_search"
            }
            
            if prominent_entity in entity_to_intent:
                self.context = entity_to_intent[prominent_entity]
                # Add to context memory (limit to last 3)
                self.context_memory.append(self.context)
                if len(self.context_memory) > 3:
                    self.context_memory.pop(0)
        
        # If no entities detected but we have a follow-up question
        elif any(follow_up in query_lower for follow_up in ["what about", "how about", "and", "also", "what else", "tell me more"]):
            # Keep the existing context
            pass
        # If question seems related to previous context based on entity memory
        elif self._is_related_to_previous_context(query_lower):
            # Keep the existing context
            pass
        else:
            # Reset context if no relevant entities and not a follow-up
            self.context = None
    
    def _extract_entities(self, query):
        """Extract potential entities from a query"""
        query_lower = query.lower()
        entities = {}
        
        # Extract locations
        location_matches = re.findall(r"in ([a-zA-Z\s]+)(?:,|\s|$)", query_lower)
        if location_matches:
            entities["location"] = location_matches
        
        # Extract time references
        time_matches = re.findall(r"at (\d{1,2}(?::\d{2})?\s*(?:am|pm)?)", query_lower)
        if time_matches:
            entities["time"] = time_matches
        
        # Extract dates
        date_matches = re.findall(r"on ([a-zA-Z]+day|tomorrow|yesterday)", query_lower)
        if date_matches:
            entities["date"] = date_matches
        
        # Extract temperature values
        temp_matches = re.findall(r"(\d+)\s*degrees", query_lower)
        if temp_matches:
            entities["temperature"] = temp_matches
        
        return entities
    
    def _is_related_to_previous_context(self, query_lower):
        """Check if a query is related to previous context based on entity memory"""
        if not self.context or not self.entity_memory:
            return False
        
        # Check if query contains any entities from memory that match current context
        if self.context == "weather" and "location" in self.entity_memory:
            for location in self.entity_memory["location"]:
                if location in query_lower:
                    return True
        
        elif self.context == "time" and "time" in self.entity_memory:
            for time in self.entity_memory["time"]:
                if time in query_lower:
                    return True
        
        # Check for simple references that might indicate relation to previous context
        context_references = {
            "weather": ["it", "temperature", "outside", "climate", "forecast"],
            "time": ["now", "then", "today", "timing", "schedule"],
            "youtube_search": ["video", "watch", "channel", "clip"]
        }
        
        if self.context in context_references:
            for ref in context_references[self.context]:
                if ref in query_lower:
                    return True
        
        return False
    
    def _generate_contextual_response(self, query):
        """Generate a response based on the current context"""
        if not self.context:
            return None
        
        if self.context == "weather":
            # Extract location if present
            location_match = re.search(r"in ([a-zA-Z\s]+)", query.lower())
            location = location_match.group(1) if location_match else "your area"
            return f"I'll check the weather in {location}."
        
        elif self.context == "time":
            if "tomorrow" in query.lower():
                return "I can tell you what time it will be tomorrow, but I can't predict tomorrow's events."
            else:
                return "Are you asking about a specific time or the current time?"
        
        elif self.context == "youtube_search":
            search_terms = self._extract_search_query(query)
            if search_terms:
                return f"Would you like me to search for '{search_terms}' on YouTube?"
            else:
                return "I can search YouTube for you. What would you like to watch?"
        
        return None
    
    def _save_to_history(self, query, response, intent, confidence):
        """Save an interaction to conversation history"""
        self.conversation_history.append({
            "query": query,
            "response": response,
            "intent": intent,
            "confidence": confidence,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        # Save conversation history periodically (every 5 conversations)
        if len(self.conversation_history) % 5 == 0:
            self.save_conversation_history()
    
    def _is_question(self, query):
        """Determine if a query is a question"""
        query_lower = query.lower().strip()
        
        # Check for question marks
        if query_lower.endswith('?'):
            return True
        
        # Check for question words at the beginning
        first_word = query_lower.split()[0] if query_lower else ""
        if first_word in self.question_words:
            return True
        
        # Check for inverted sentence structure (e.g., "Is it...")
        if len(query_lower.split()) >= 2:
            first_two_words = " ".join(query_lower.split()[:2])
            question_beginnings = [
                "do you", "can you", "will you", "could you", "would you", 
                "is it", "are there", "is there", "are you", "was it",
                "have you", "has it", "did you", "does it", "should i"
            ]
            if any(beginning in first_two_words for beginning in question_beginnings):
                return True
        
        return False
    
    def _extract_key_concepts(self, query):
        """Extract key concepts from a query after removing stopwords"""
        query_lower = query.lower()
        
        # Tokenize and remove stopwords, punctuation
        tokens = word_tokenize(query_lower)
        meaningful_tokens = [
            token for token in tokens 
            if token not in self.stop_words and token not in string.punctuation
        ]
        
        # Apply synonyms to standardize concepts
        standardized_concepts = []
        for token in meaningful_tokens:
            found_synonym = False
            for concept, synonyms in self.synonym_map.items():
                if token == concept or token in synonyms:
                    standardized_concepts.append(concept)
                    found_synonym = True
                    break
            
            if not found_synonym:
                standardized_concepts.append(token)
        
        # Count occurrences to identify main concepts
        concept_counts = Counter(standardized_concepts)
        main_concepts = [concept for concept, count in concept_counts.most_common(3)]
        
        return main_concepts
    
    def _generate_clarification_request(self, query):
        """Generate a request for clarification when we don't understand a question"""
        # Extract key concepts
        concepts = self._extract_key_concepts(query)
        
        if not concepts:
            return random.choice([
                "I'm not sure I understand what you're asking. Could you rephrase that?",
                "I didn't quite catch what you meant. Can you ask in a different way?",
                "I'm having trouble understanding your question. Can you provide more details?",
                "I don't understand what you're asking. Could you try again with different wording?"
            ])
        
        # Try to generate a more specific clarification based on detected concepts
        key_concept = concepts[0] if concepts else ""
        
        if key_concept in self.synonym_map:
            related_concepts = self.synonym_map[key_concept]
            return random.choice([
                f"I see you're asking about {key_concept}. Could you be more specific about what you want to know?",
                f"I understand you're interested in {key_concept}. What exactly would you like to know about it?",
                f"Your question seems to be about {key_concept}. Could you provide more details so I can help better?",
                f"Are you asking about {key_concept} or {random.choice(related_concepts) if related_concepts else 'something related'}? Could you clarify?"
            ])
        
        # General clarification if no specific concept is recognized
        return random.choice([
            "I'm not sure I fully understand what you're asking. Could you rephrase your question?",
            "I'm having trouble understanding your question. Can you ask in a different way?",
            "Could you provide more details about what you're asking? I want to make sure I understand correctly.",
            "I didn't quite get that. Could you try asking your question differently?"
        ])
    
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
        """Get weather information - placeholder for actual weather API integration"""
        return f"I would fetch weather for {location} if I had a weather API integrated."
    
    def search_knowledge(self, query):
        """Search for specific knowledge or facts"""
        return f"I would search for information about '{query}' if connected to a knowledge database."
    
    def add_training_data(self, tag, patterns, responses):
        """Add new training data to the intents"""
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
        
        # Reload intents
        with open(self.intents_file, 'r') as f:
            self.intents = json.load(f)
        
        return f"Added new training data for '{tag}'."
    
    def open_youtube_search(self, query):
        """Open YouTube search results for a query"""
        search_url = f"{self.youtube_base_url}/results?search_query={quote_plus(query)}"
        webbrowser.open(search_url)
        return f"Opening YouTube search results for '{query}'"
    
    def open_youtube_channel(self, channel_name):
        """Open a YouTube channel"""
        channel_url = f"{self.youtube_base_url}/c/{quote_plus(channel_name)}"
        webbrowser.open(channel_url)
        return f"Opening YouTube channel '{channel_name}'"
    
    def open_youtube_trending(self):
        """Open YouTube trending page"""
        trending_url = f"{self.youtube_base_url}/trending"
        webbrowser.open(trending_url)
        return "Opening YouTube trending page"
    
    def _extract_search_query(self, query):
        """Extract the search query from user input"""
        # List of phrases to remove to get the actual search query
        remove_phrases = [
            "search youtube for", "find videos about", "youtube search",
            "look up videos on", "find youtube videos", "search videos for",
            "youtube videos about", "find me videos on", "search youtube",
            "youtube tutorial on", "youtube guide for"
        ]
        
        query_lower = query.lower()
        for phrase in remove_phrases:
            if phrase in query_lower:
                return query_lower.replace(phrase, "").strip()
        return query_lower
    
    def _extract_channel_name(self, query):
        """Extract channel name from user input"""
        # List of phrases to remove to get the channel name
        remove_phrases = [
            "open youtube channel", "go to channel", "find youtube channel",
            "take me to channel", "show me channel", "youtube channel for",
            "channel of", "find channel", "open channel"
        ]
        
        query_lower = query.lower()
        for phrase in remove_phrases:
            if phrase in query_lower:
                return query_lower.replace(phrase, "").strip()
        return query_lower

# For testing the brain functionality directly
if __name__ == "__main__":
    brain = JarvisBrain()
    
    while True:
        query = input("You: ")
        if query.lower() == 'quit':
            break
        
        response = brain.think(query)
        print(f"JARVIS: {response}") 