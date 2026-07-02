# from openai import OpenAI
# from dotenv import load_dotenv
# import requests

# load_dotenv()

# client = OpenAI()

# def get_weather(city):
#     url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    
#     response = requests.get(url)
    
#     if response.status_code == 200:
#         return f"The weather in {city} is {response.text}"
    
#     return "Something went wrong"

# def main():
#     user_query = input("> ")
#     response = client.chat.completions.create(
#         model = "gpt-5.4-mini",
#         messages = [
#             {"role" : "user", "content": user_query}
#         ]
#     )
    
#     print(f"out: {response.choices[0].message.content}")


# main()

# print(get_weather("goa"))


# # weather api --> https://wttr.in/{city}?format=%C+%t



# # from openai import OpenAI
# # from dotenv import load_dotenv

# # load_dotenv()

# # client = OpenAI()

# # def main():
# #     while True:
# #         user_query = input("> ")

# #         if user_query.lower() == "exit":
# #             break

# #         response = client.responses.create(
# #             model="gpt-5-mini",
# #             input=user_query
# #         )

# #         print(response.output_text)

# # main()

from agents.weather_agent import run_agent


def main():

    while True:

        query = input("> ")

        if query.lower() == "exit":
            break

        answer = run_agent(query)

        print("\n🤖", answer)


if __name__ == "__main__":
    main()