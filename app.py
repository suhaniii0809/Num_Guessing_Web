from flask import Flask, render_template, request
import random

app = Flask(__name__)

number = random.randint(1, 100)
attempts = 0
message = "Guess a number between 1 and 100!"

# AI guesses
ai_guesses = []
ai_guess = None
show_number = False


@app.route("/", methods=["GET", "POST"])
def game():
    global number, attempts, message, ai_guesses, ai_guess, show_number

    if request.method == "POST":

        if "reset" in request.form:
            number = random.randint(1, 100)
            attempts = 0
            message = "New game started! Guess a number."
            ai_guesses = []
            ai_guess = None
            show_number = False

        else:
            guess = int(request.form["guess"])
            attempts += 1

            # User's guess result
            if guess < number:
                message = "📉 Too Low! Try again."

            elif guess > number:
                message = "📈 Too High! Try again."

            else:
                message = f"🎉 Correct! You won! The number was {number}."

            # AI makes a NEW guess every attempt
            available_numbers = [
                n for n in range(1, 101)
                if n not in ai_guesses
            ]

            ai_guess = random.choice(available_numbers)
            ai_guesses.append(ai_guess)

            show_number = True

    return render_template(
        "index.html",
        message=message,
        attempts=attempts,
        number=ai_guess,
        show_number=show_number
    )


if __name__ == "__main__":
    app.run(debug=True)