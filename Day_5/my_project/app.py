import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
UPLOAD_FOLDER = '.'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return "No file part", 400

    file = request.files['image']
    if file.filename == '':
        return "No selected file", 400

    if file:
        # Read image data directly (similar to your source read)
        image_data = file.read()

        # Save to database/destination as photo_copy.jpg (similar to your destination write)
        destination_path = os.path.join(
            app.config['UPLOAD_FOLDER'], 'photo_copy.jpg')
        with open(destination_path, 'wb') as destination:
            destination.write(image_data)

        # TODO: Add Google Drive API integration here if you want to
        # upload 'photo_copy.jpg' directly to the user's Google Drive.

        return "Image uploaded and copied successfully as photo_copy.jpg!"


if __name__ == '__main__':
    app.run(debug=True, port=5000)
