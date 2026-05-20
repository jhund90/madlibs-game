print("Welcome to the Mad Libs Game!")
print("Lets play a game where you will fill in the blanks to create a funny story.\n")

name = input("Enter a name: ")
years = input("Enter a number of years: ")
noun = input("Enter a noun: ")
adjective1 = input("Enter an adjective: ")
adjective2 = input("Enter an adjective: ")
verb = input("Enter a verb: ")


print(f"\nHello, my name is {name} and I've been working at at Saddle Creek for {years} years.")
print(f"Today was my first day on call and I received a call to talk about {noun}.")
print(f"After we talked about {noun}, we spent 5 mins on a call. I thought they sounded {adjective1}, so I ended the call to get water.")
print(f"And that's when everything went black, I thought I seen something, that's when I starting {verb}")
print(f"I was {adjective2} when I woke up and realized that was my last day on call.\n")

input("Press Enter to exit...")