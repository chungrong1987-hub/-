
from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    return "修仙遊戲主頁"

@app.route('/attribute')
def attribute():
    return render_template('attribute_panel.html')

@app.route('/skill')
def skill():
    return render_template('skill_panel.html')

@app.route('/cultivation')
def cultivation():
    return render_template('cultivation_panel.html')

@app.route('/sect')
def sect():
    return render_template('sect_panel.html')

@app.route('/upgrade')
def upgrade():
    return render_template('upgrade_panel.html')

@app.route('/fusion')
def fusion():
    return render_template('fusion_panel.html')

@app.route('/equipment')
def equipment():
    return render_template('equipment_panel.html')

@app.route('/battle')
def battle():
    return render_template('battle_result_panel.html')

@app.route('/combat')
def combat():
    return render_template('combat_panel.html')

if __name__ == '__main__':
    app.run(debug=True)
