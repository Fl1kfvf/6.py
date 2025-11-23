from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/images'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def mission():
    return render_template('index.html', title='Марс', content='Миссия колонизация марса')

@app.route('/index')
def index():
    return render_template('index.html', title='Девиз', content='И на Марсе будут яблони цвести!')

@app.route('/promotion')
def promotion():
    phrases = [
        "Человечество вырастает из детства.",
        "Человечеству мала одна планета.",
        "Мы сделаем обитаемыми безжизненные пока планеты.",
        "И начнем с Марса!",
        "Присоединяйся!"
    ]
    return render_template('promotion.html', phrases=phrases)

@app.route('/image_mars')
def image_mars():
    return render_template('image_mars.html')

@app.route('/astronaut_selection', methods=['GET', 'POST'])
def astronaut_selection():
    if request.method == 'POST':
        surname = request.form['surname']
        name = request.form['name']
        email = request.form['email']
        education = request.form['education']
        profession = request.form['profession']
        gender = request.form['gender']
        motivation = request.form['motivation']
        stay_on_mars = request.form.get('stay_on_mars', 'Нет')
        print(f"Получена заявка: {surname} {name}, {email}")
        return redirect(url_for('index'))

    return render_template('astronaut_selection.html')

@app.route('/results/<nickname>/<int:level>/<float:rating>')
def results(nickname, level, rating):
    return render_template('results.html', nickname=nickname, level=level, rating=rating)

@app.route('/photo/<nickname>', methods=['GET', 'POST'])
def photo(nickname):
    filename = None
    if request.method == 'POST':
        if 'photo' in request.files:
            file = request.files['photo']
            if file and allowed_file(file.filename):
                filename = secure_filename(f"{nickname}_{file.filename}")
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    uploaded_photos = [f for f in os.listdir(app.config['UPLOAD_FOLDER'])
                       if f.startswith(nickname)]
    if uploaded_photos:
        filename = uploaded_photos[0]
    return render_template('photo.html', nickname=nickname, filename=filename)

@app.route('/carousel')
def carousel():
    return render_template('carousel.html')

if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(host='127.0.0.1', port=8080, debug=True)