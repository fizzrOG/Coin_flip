from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = '1v12668'


def flip_coins(number_of_flips):
    heads = 0
    tails = 0
    for _ in range(number_of_flips):
        if random.randint(0, 1) == 1:
            heads += 1
        else:
            tails += 1
    if heads > tails:
        winner = "heads"
    elif tails > heads:
        winner = "tails"
    else:
        winner = "even"
    return {"heads": heads, "tails": tails, "winner": winner, "total": number_of_flips}


@app.route('/', methods=['GET', 'POST'])
def index():
    if 'history' not in session:
        session['history'] = []
    result = None
    if request.method == 'POST':
        number_of_flips = int(request.form.get('number_of_flips', 1))
        result = flip_coins(number_of_flips)
        session['history'].append(result)
        session.modified = True
    return render_template('index.html', result=result, history=session['history'])


if __name__ == '__main__':
    app.run(debug=True)
