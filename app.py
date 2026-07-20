from flask import Flask, render_template
import random

app = Flask(__name__)

player = {
    'strength': 30,
    'power_strength': 5,
    'moneyT': 75,
    'stamina': 30,
    'power_stamina': 5,
    'moneyS': 75,
    'energy': 100,
    'money': 0,
    'work': 0,
    'fortuna': 2,
    'death': 5000,
}

@app.route('/')
def home():
    return render_template('index.html', **player)

@app.route('/train', methods=['POST'])
def train():
    player['strength'] += player['power_strength']
    player['energy'] -= 30
    player['stamina'] -= 1
    if int(player['fortuna']) >= player['death'] or player['energy'] <= 0 or player['stamina'] <= 0 or player['strength'] <= 0:
        player['strength'] = 30
        player['energy'] = 100
        player['money'] = 0
        player['moneyT'] = 75
        player['moneyS'] = 75
        player['stamina'] = 30
        player['fortuna'] = 2
        player['power_stamina'] = 5
        player['power_strength'] = 5
        return render_template('death.html', **player)
    else:
        return render_template('index.html', **player)

@app.route('/trains', methods=['POST'])
def trains():
    player['strength'] -= 1
    player['energy'] -= 30
    player['stamina'] += player['power_stamina']
    if int(player['fortuna']) >= player['death'] or player['energy'] <= 0 or player['stamina'] <= 0 or player['strength'] <= 0:
        player['strength'] = 30
        player['energy'] = 100
        player['money'] = 0
        player['moneyT'] = 75
        player['moneyS'] = 75
        player['stamina'] = 30
        player['fortuna'] = 2
        player['power_stamina'] = 5
        player['power_strength'] = 5
        return render_template('death.html', **player)
    else:
        return render_template('index.html', **player)

@app.route('/sleep', methods=['POST'])  
def sleep():
    player['energy'] += player['stamina'] * 0.5
    player['stamina'] -= 1
    player['strength'] -= 1
    if int(player['fortuna']) >= player['death'] or player['energy'] <= 0 or player['stamina'] <= 0 or player['strength'] <= 0:
        player['strength'] = 30
        player['energy'] = 100
        player['money'] = 0
        player['moneyT'] = 75
        player['moneyS'] = 75
        player['stamina'] = 30
        player['fortuna'] = 2
        player['power_stamina'] = 5
        player['power_strength'] = 5
        return render_template('death.html', **player)
    else:
        return render_template('index.html', **player)

@app.route('/work', methods=['POST'])
def work():
    player['money'] += player['strength'] * 0.5
    player['energy'] -= 25
    player['fortuna'] *= 1.5
    player['fortuna'] = int(player['fortuna'])
    player['death'] = random.randint(0, 100000)
    if int(player['fortuna']) >= player['death'] or player['energy'] <= 0 or player['stamina'] <= 0 or player['strength'] <= 0:
        player['strength'] = 30
        player['energy'] = 100
        player['money'] = 0
        player['moneyT'] = 75
        player['moneyS'] = 75
        player['stamina'] = 30
        player['fortuna'] = 2
        player['power_stamina'] = 5
        player['power_strength'] = 5
        return render_template('death.html', **player)
    else:
        return render_template('index.html', **player)

#shop
@app.route('/shop', methods=['POST'])
def shop():
    return render_template('shop.html', **player)

@app.route('/baton', methods=["POST"])
def batom():
    if player['money'] >= 25:
        player['energy'] += 50
        player['money'] -= 25
        return render_template('shop.html', **player)
    else:
        return render_template('cansel.html', **player)
    
@app.route('/gira', methods=['POST'])
def gira():
    if player['money'] >= player['moneyT']:
        player['power_strength'] += 10
        player['money'] -= player['moneyT']
        player['moneyT'] *= 1.25
        player['moneyT'] = int(player['moneyT'])
        player['money'] = int(player['money'])
        return render_template('shop.html', **player)
    else:
        return render_template('cansel.html', **player)
    
@app.route('/giras', methods=['POST'])
def giras():
    if player['money'] >= player['moneyS']:
        player['power_stamina'] += 10
        player['money'] -= player['moneyS']
        player['moneyS'] *= 1.25
        player['money'] = int(player['money'])
        player['moneyS'] = int(player['moneyS'])
        return render_template('shop.html', **player)
    else:
        return render_template('cansel.html', **player)
    
@app.route('/alg', methods=['POST'])
def alg():
    if player['money'] >= 100:
        player['stamina'] -= 10
        player['strength'] -= 10
        player['money'] -= 100
        player['fortuna'] = 2
        return render_template('shop.html', **player)
    else:
        return render_template('cansel.html', **player)

    
if __name__ == '__main__':
    app.run(debug=True)

