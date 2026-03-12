import google.generativeai as genai
import os

def main():
    print("Hello from langgraph-learning!")


    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)


if __name__ == "__main__":
    main()


