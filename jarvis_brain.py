import google.generativeai as genai
import os
import json
import requests
from dotenv import load_dotenv

# Load environment variables from .env file (if exists)
load_dotenv()

# Configuration for the AI brain
class JarvisBrain:
    def __init__(self):
        """Initialize the JARVIS brain with AI capabilities"""
        # Try to get API key from environment variable
        self.api_key = os.getenv("AIzaSyA7_zG8P0ZY0PNIWxEouYHNOhGhUbLyGOM")
        
        if not self.api_key:
            print("Warning: GOOGLE_API_KEY not found in environment variables.")
            print("Please set your API key to enable AI brain functionality.")
            print("You can get an API key from https://makersuite.google.com/")
            self.is_enabled = False
        else:
            # Configure the generative AI with the API key
            genai.configure(api_key=self.api_key)
            self.is_enabled = True
            
            # Set up the model
            generation_config = {
                "temperature": 0.7,
                "top_p": 0.95,
                "top_k": 40,
                "max_output_tokens": 1024,
            }
            
            safety_settings = [
                {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
                {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"},
            ]
            
            # Initialize the model
            try:
                self.model = genai.GenerativeModel(
                    model_name="gemini-pro",
                    generation_config=generation_config,
                    safety_settings=safety_settings
                )
                
                # Initialize chat history
                self.chat = self.model.start_chat(
                    history=[
                        {
                            "role": "user",
                            "parts": ["You are JARVIS, an AI assistant. You are helpful, creative, clever, and very friendly. You keep responses concise but informative."]
                        },
                        {
                            "role": "model",
                            "parts": ["I am JARVIS, your AI assistant. I'm here to help you with information, tasks, and creative solutions. I'll keep my responses concise but informative. How can I assist you today?"]
                        }
                    ]
                )
                print("JARVIS Brain initialized successfully!")
            except Exception as e:
                print(f"Error initializing AI model: {e}")
                self.is_enabled = False

    def direct_api_call(self, prompt):
        """Make a direct API call to Gemini API"""
        if not self.is_enabled:
            return "API key not configured. Please set up your API key first."

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={self.api_key}"
        
        headers = {
            'Content-Type': 'application/json'
        }
        
        data = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        }
        
        try:
            response = requests.post(url, headers=headers, json=data)
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.json()
        except requests.exceptions.RequestException as e:
            return f"Error making API call: {str(e)}"
    
    def think(self, query):
        """Process a query through the AI brain and return a response"""
        if not self.is_enabled:
            return "I'm sorry, my AI brain is not enabled. Please set up the API key to enable advanced thinking capabilities."
        
        try:
            # Send the query to the AI model
            response = self.chat.send_message(query)
            return response.text
        except Exception as e:
            print(f"Error in AI processing: {e}")
            return f"I encountered an error while processing your request. {str(e)}"
    
    def get_weather(self, location):
        """Get weather information for a specific location"""
        try:
            # Use a weather API to get weather information
            # This is a placeholder - you would need to implement with a real weather API
            weather_info = f"I would show weather for {location} here if connected to a weather API."
            return weather_info
        except Exception as e:
            return f"Error getting weather information: {str(e)}"
    
    def search_knowledge(self, query):
        """Search for specific knowledge or facts"""
        # This could be expanded to use specific knowledge APIs or databases
        return self.think(f"Give me factual information about: {query}")

# For testing the brain functionality directly
if __name__ == "__main__":
    brain = JarvisBrain()
    if brain.is_enabled:
        # Test direct API call
        test_prompt = "Explain how AI works in a few words"
        print(f"Testing direct API call with prompt: {test_prompt}")
        response = brain.direct_api_call(test_prompt)
        print(f"Direct API Response: {response}")
        
        # Test regular think method
        test_query = "What can you tell me about artificial intelligence?"
        print(f"\nTest Query: {test_query}")
        response = brain.think(test_query)
        print(f"Response: {response}")
    else:
        print("Brain functionality is disabled. Please set up your API key.")