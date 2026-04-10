def get_response(user_input):
    user_input = user_input.lower()

    # Greeting
    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return "Hi! I am your fitness chatbot 💪 How can I help you?"

    # Workout
    elif any(word in user_input for word in ["workout", "exercise", "train"]):
        return "Try this workout: 10 pushups, 15 squats, 20 jumping jacks for 3 sets."

    # Diet
    elif any(word in user_input for word in ["diet", "food", "nutrition"]):
        return "Eat protein-rich foods like eggs, chicken, fruits, and vegetables. Avoid junk food."

    # Weight loss
    elif "lose weight" in user_input or "weight loss" in user_input:
        return "For weight loss: do cardio, maintain calorie deficit, and stay consistent."

    # Muscle gain
    elif "gain muscle" in user_input or "build muscle" in user_input:
        return "For muscle gain: do strength training and eat high-protein foods."

    # BMI instruction
    elif "bmi" in user_input:
        return "Please enter your weight (kg) and height (m) like this: weight 70 height 1.7"

    # BMI calculation
    elif "weight" in user_input and "height" in user_input:
        try:
            words = user_input.split()

            weight = None
            height = None

            for i in range(len(words)):
                if words[i] == "weight":
                    weight = float(words[i + 1])
                elif words[i] == "height":
                    height = float(words[i + 1])

            if weight and height:
                bmi = weight / (height ** 2)

                if bmi < 18.5:
                    category = "Underweight"
                elif bmi < 25:
                    category = "Normal weight"
                elif bmi < 30:
                    category = "Overweight"
                else:
                    category = "Obese"

                return f"Your BMI is {round(bmi, 2)} ({category})"
            else:
                return "Please provide both weight and height."

        except:
            return "Invalid format. Example: weight 70 height 1.7"

    # Water intake
    elif "water" in user_input:
        return "Drink at least 2-3 liters of water daily to stay hydrated."

    # Sleep
    elif "sleep" in user_input:
        return "Get 7–8 hours of sleep daily for better recovery and fitness."

    # Motivation
    elif any(word in user_input for word in ["motivation", "lazy", "tired"]):
        return "Stay consistent! Small progress every day leads to big results 💪"

    # Beginner
    elif "beginner" in user_input:
        return "Start with light exercises like walking, stretching, and basic workouts."

    # Thank you
    elif "thank" in user_input:
        return "You're welcome! Stay fit and healthy 💪"

    # Default
    else:
        return "Sorry, I didn't understand. You can ask about workout, diet, BMI, or fitness tips."