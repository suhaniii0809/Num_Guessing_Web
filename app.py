from flask import Flask, render_template, request
import random

app = Flask(__name__)

number = random.randint(1, 100)
attempts = 0
message = "Guess a number between 1 and 100!"
show_number = False


@app.route("/", methods=["GET", "POST"])
def game():
    global number, attempts, message, show_number

    if request.method == "POST":

        if "reset" in request.form:
            number = random.randint(1, 100)
            attempts = 0
            message = "New game started! Guess a number."
            show_number = False

        else:
            guess = int(request.form["guess"])
            attempts += 1

            if guess < number:
                message = "📉 Too Low! Try again."

            elif guess > number:
                message = "📈 Too High! Try again."

            else:
                message = f"🎉 Correct! You won! The number was {number}."

            # AI number will be visible after every guess
            show_number = True

    return render_template(
        "index.html",
        message=message,
        attempts=attempts,
        number=number,
        show_number=show_number
    )


if __name__ == "__main__":
    app.run(debug=True)