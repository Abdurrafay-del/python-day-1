print("Hey, I am your AI Client Bot")

name = input("What is your business name? ")
problem = input("what is the biggest problem in your business right now? ")
leads = input("How many new customres you want per month ")

print(f"Okay {name}, so your main problem is {problem}.")
print(f"Your goal is {leads} new customers per month.")
print(f"I can build you a chatbot + landing page to help with that.")

budget = input("Do you have a bidget for this? yes/no: ")

if budget.lower() == "yes":
    print ("Great, let's talk.")
else:
    print("No problem, I can show you a free demo first.")