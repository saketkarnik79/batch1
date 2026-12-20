# Example 1: Greeting message for morning
# Input: 9 AM
# Output: "Good Morning!"

# Example 2: Greeting message for afternoon
# Input: 2 PM
# Output: "Good Afternoon!"

# Example 3: Greeting message for evening
# Input: 7 PM
# Output: "Good Evening!"
import datetime
current_time = datetime.datetime.now().time()
current_hour = current_time.hour
# Checkthe current hour & print the appropriate greeting message
if current_hour < 12:
    print("Good Morning!")
elif current_hour < 16:
    print("Good Afternoon!")
elif current_hour < 20:
    print("Good Evening!")
else:
    print("Good Night!")