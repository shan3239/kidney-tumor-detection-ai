# Kidney Tumor Detection Web App

A Django-based web application for kidney image analysis, tumor classification, and segmentation. The project provides user registration, personal information capture, image upload, and kidney condition reporting using pre-trained Keras models.

## Features

- User registration and login
- Personal information form and database view
- Kidney image upload for analysis
- Tumor vs normal classification using a CNN model
- Kidney segmentation output for both normal and tumor cases
- Domain result page with health recommendations
- Responsive UI with static assets and templates

## Technologies

- Django
- SQLite
- TensorFlow / Keras
- OpenCV
- Pillow
- NumPy
- HTML / CSS / JavaScript

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/shan3239/kidney-tumor-detection-ai.git
   cd kidney-tumor-detection-ai
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser

## Usage

1. Open the landing page
2. Register a new account
3. Log in using your credentials
4. Fill in personal information on the profile form
5. Go to the deploy page and upload a kidney image
6. View classification results and segmentation output
7. Check the personal database page for stored records

## Model Information

The application uses three pre-trained Keras models:

- **LENET.h5**: CNN model for classifying kidney images as normal or tumor
- **NORMAL.h5**: Segmentation model for normal kidney images
- **TUMOR.h5**: Segmentation model for tumor kidney images

**Note**: Models are loaded with absolute paths in the current implementation. For production deployment, update paths to use Django settings or relative paths.

## Project Structure

- `manage.py`
- `requirements.txt`
- `.gitignore`
- `PROJECT/`
  - `settings.py`
  - `urls.py`
  - `wsgi.py`
  - `asgi.py`
- `APP/`
  - `views.py`
  - `models.py`
  - `forms.py`
  - `urls.py`
  - `LENET.h5`
  - `NORMAL.h5`
  - `TUMOR.h5`
- `templates/`
  - `1_Landing.html`
  - `2_Register.html`
  - `3_Login.html`
  - `4_Home.html`
  - `5_Teamates.html`
  - `6_Domain_Result.html`
  - `7_Problem_Statement.html`
  - `8_Per_Info.html`
  - `9_Deploy.html`
  - `10_Per_Database.html`
- `static/`
  - `css/`
  - `js/`
- `media/`
  - `images/`

## Important Notes

- The app currently loads model files using an absolute path in `APP/views.py`
- For deployment, update model paths to use relative paths or Django settings
- `DEBUG = True` and `ALLOWED_HOSTS = []` are configured for development only
- Ensure `MEDIA_ROOT` and `MEDIA_URL` are properly set if deploying to production

## Recommended Improvements

- Replace absolute model paths with dynamic references
- Add form validation and error handling on upload
- Secure media serving for production
- Add unit tests for views and model behavior
- Implement user authentication improvements
- Add logging and monitoring

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This application is for educational and research purposes only. It is not intended for medical diagnosis or treatment. Always consult with qualified healthcare professionals for medical advice and decisions.

## Acknowledgments

- Built with Django web framework
- Machine learning models trained using TensorFlow/Keras
- Image processing with OpenCV and Pillow

## Contact

For questions or support, please open an issue on GitHub or contact the maintainers.