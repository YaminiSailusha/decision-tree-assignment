def get_input(question):
    while True:
        ans = input(question).lower()
        if ans in ["yes", "no"]:
            return ans
        else:
            print("Please enter only 'yes' or 'no'.")

def daily_reflection():
    task = get_input("Did you complete your main task? (yes/no): ")

    if task == "yes":
        focus = get_input("Were you focused? (yes/no): ")
        if focus == "yes":
            print("Highly Productive Day")
        else:
            print("Average Day")
    else:
        waste = get_input("Did you waste time? (yes/no): ")
        if waste == "yes":
            print("Unproductive Day")
        else:
            print("Low Productivity")

daily_reflection()