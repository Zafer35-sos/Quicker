
from google import genai
import colorama
import os

colorama.init(autoreset=True)
Green=colorama.Fore.GREEN
Reset=colorama.Style.RESET_ALL

#set up 
client = genai.Client(api_key="YOUR_API_KEY_HERE")#insert your api key here

def generate_response():

    #create a chat with the AI model
    chat = client.chats.create(
            model="gemini-2.0-flash"   
    )
    while True:
        message = input(f"{Green}You: {Reset}")
        if message.lower() in ['exit', 'quit']:
            print("Exiting AI chat.")
            break
        response = chat.send_message(message)
        print(f"{Green}AI: {Reset}{response.text}")
        
        #upload a file to the chat
        if message.lower() == 'upload':
            files = input("Enter the file path to upload: ")
            uploaded_file = client.files.upload(file = files)
            response = chat.send_message(f"Please analyze the content of the uploaded file: {uploaded_file}")
            print(f"{Green}AI: {Reset}{response.text}")
    

if __name__ == '__main__':
    generate_response()