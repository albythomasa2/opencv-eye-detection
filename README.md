# 👁️ Eye Detection using OpenCV

A simple Python project that uses **OpenCV and Haar Cascade classifiers** to detect faces and eyes in images and estimate whether the eyes are open or closed.

## 📌 About the Project

This project processes two images:
- `eyes_open.jpg` – An image with open eyes.
- `eyes_closed.jpg` – An image with closed eyes.

It detects faces, identifies eyes within the detected face regions, and draws rectangles around them.

The program then estimates the eye state based on the number of detected eyes:
- **2 or more detected eyes:** Eyes are considered open.
- **Fewer than 2 detected eyes:** Eyes are considered closed.

## ✨ Features

- Face detection using Haar Cascade.
- Eye detection within detected face regions.
- Visual bounding boxes around faces and eyes.
- Basic open/closed eye classification.
- Displays both processed images in separate windows.

## 🛠️ Technologies Used

- Python
- OpenCV
- Haar Cascade Classifiers

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/albythomasa2/Eye-Detection.git
cd Eye-Detection
```

**2. Install the dependencies**

```bash
pip install opencv-python
```

**3. Download the Haar Cascade XML files**

Download these two files from the OpenCV GitHub repository:

- `haarcascade_frontalface_default.xml`
- `haarcascade_eye.xml`

Place them inside a folder named `haarcascades` in the project directory.

Your project structure should look like this:

```text
Eye-Detection/
├── haarcascades/
│   ├── haarcascade_frontalface_default.xml
│   └── haarcascade_eye.xml
├── eyes_open.jpg
├── eyes_closed.jpg
├── something.py
└── README.md
```

## ▶️ Usage

Update the image and Haar Cascade paths in `something.py` to match your project directory.

Run the program:

```bash
python something.py
```

Two windows will appear displaying the processed images, with rectangles indicating detected faces and eyes.

Press any key to close the windows.

## ⚙️ How It Works

1. Loads the two input images.
2. Loads the face and eye Haar Cascade classifiers.
3. Converts both images to grayscale.
4. Detects faces in each image.
5. Detects eyes within each detected face.
6. Draws rectangles around detected faces and eyes.
7. Estimates whether the eyes are open or closed based on the number of detected eyes.
8. Displays the processed images.

## ⚠️ Limitations

- Eye-state classification is based only on the number of detected eyes.
- Haar Cascade detection is sensitive to lighting, image quality, and face orientation.
- The program currently processes static images rather than a live camera feed.
- Detection does not guarantee accurate identification of eye state.

## 🚀 Future Improvements

- Add real-time eye detection using a webcam.
- Improve eye-state classification accuracy.
- Add support for multiple faces.
- Experiment with more advanced computer vision techniques.

---

**Made with Python and OpenCV.**