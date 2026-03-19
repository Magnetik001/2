from flask import Flask, render_template_string, request

app = Flask(__name__)


@app.route("/", methods=['POST', 'GET'])
def load_photo():
    if request.method == 'POST':
        file = request.files['file']
        file.save('static/img/photo.png')

    html_file = render_template_string("""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Отбор астронавтов</title>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta1/dist/css/bootstrap.min.css">
        <link rel="stylesheet" href="/static/css/style.css">
    </head>
    <body>
        <h1>Загрузка фотографии</h1>
        <h3>для участия в миссии</h3>
        <div class="container">
            <form method="POST" enctype="multipart/form-data">
                <p>Приложите фотографию</p>
                <input type="file" name="file" class="photo">
                <img src="/static/img/photo.png" class="img-photo">
                <button type="submit" class="btn">Отправить</button>
            </form>
        </div>
    </body>
    </html>
    """)
    return html_file


if __name__ == "__main__":
    app.run(port=8080, host="127.0.0.1", debug=True)