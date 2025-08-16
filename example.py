import cv2
from transformers import pipeline
import torch
from PIL import Image
import requests

# Load pre-trained models
image_classifier = pipeline("image-classification", model="google/vit-base-patch16-224")
nlp = pipeline("question-answering")

# Function to recognize objects in an image
def recognize_image(image_path):
    image = Image.open(image_path)
    predictions = image_classifier(image)
    return predictions

# Function to generate a response based on user query
def answer_question(predictions, question):
    # Prepare the context based on recognized objects
    context = "The image contains: " + ", ".join([pred['label'] for pred in predictions])
    
    # Answer the question using the NLP model
    result = nlp(question=question, context=context)
    return result['answer']

# Example usage
if __name__ == "__main__":
    # Load an image from the local file system or a URL
    image_path = "dog.jpg"  # Replace with your image path
    
    # Recognize objects in the image
    predictions = recognize_image(image_path)
    
    # Print recognized objects
    print("Recognized Objects:", [pred['label'] for pred in predictions])
    
    # Ask a question about the image
    question = "What animals are in the image?"
    answer = answer_question(predictions, question)
    
    print("Q:", question)
    print("A:", answer)
