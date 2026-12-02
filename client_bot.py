print("Hey, I'm your Ai Clinet Bot")

name = input("What is your business name?")
problem = input("What is your biggets problem in the business right now?")
problem = problem.lower()
leads = input("How many new customers do you want per month?")

print(f"Okay{name}, so your problem is {problem}.")
print(f"your goal is {leads} new customers per month")

if "customer" in problem:
    print("You need Meta Ads + a landing page to get more customers.")
elif"time" in problem:
    print("You need automation to save your time.")
elif"sales" in problem:
    print("You need a better sales script + follow up system.")
else:
    print("A chatbot can help with that.")

    budget = input("Do you have a budget for this? yes/no: ")

    if budget.lower()=="yes":
        print("Great,let's talk.")
    else:
        print("No problem my prices are pretty reasonable it wont cost you much, I can also show you a free demo first.")



