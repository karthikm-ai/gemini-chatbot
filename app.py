
from google import genai
from settings import GEMINI_API_KEY


# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def generate_resp(prompt, chat_history):
    """Generate a response using Gemini API."""

    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            previous_interaction_id=chat_history
        )

        return (
            interaction.output_text,
            interaction.id
        )

    except Exception as e:
        print("\nError communicating with Gemini API:", e)
        return None, chat_history


def main():

    print("=" * 45)
    print("       Welcome to Karthik's Chatbot")
    print("=" * 45)
    print("Type 'exit' to end the conversation.\n")

    chat_history = None

    while True:

        prompt = input("You: ").strip()

        # Check empty input
        if not prompt:
            print("Please enter a message.\n")
            continue

        # Exit chatbot
        if prompt.lower() in ["exit", "quit", "bye"]:
            print("\nKarthik's Chatbot: Goodbye! Have a nice day.")
            break

        # Generate AI response
        response, chat_history = generate_resp(
            prompt,
            chat_history
        )

        if response:
            print("\nKarthik's Chatbot:", response, "\n")


if __name__ == "__main__":
    main()
