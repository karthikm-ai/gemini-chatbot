from google import genai  

from settings import GEMINI_API_KEY

def generate_resp(prompt):
    client = genai.Client(api_key=GEMINI_API_KEY)

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input= prompt
    )


    return interaction.output_text

def main():

    print("="*20)
    print("Welcome to the karthik chatbot...")
    print("="*20, "\n")

    while True:
        prompt = input("chatbot:")

        resp = generate_resp(prompt)
        print('karthik: ', resp) 

        choice = input("Do you want to continue? (y/n): ").lower()
        if choice == 'yes' or choice == 'y' or choice == 's':
            print("We'll see you again!")
            break 

if __name__ == "__main__":
    main()