# Animal Selector & File Upload Web Application

A modern Flask-based web application that allows users to select animals and view their images, as well as upload files to get detailed information about them.

## Features

- **Animal Selection**: Choose from cat, dog, or elephant and view their images
- **File Upload**: Upload any file type and get information about filename, size, and type
- **Modern UI**: Beautiful, responsive design with smooth animations
- **Drag & Drop**: Support for drag and drop file uploads
- **Real-time Updates**: Dynamic content updates without page refresh

## Screenshots

The application features:
- Two main boxes: Animal Selection and File Upload
- Results section that displays animal images or file information
- Responsive design that works on all devices
- Beautiful gradient background and modern card-based layout

## Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package installer)

### Setup

1. **Clone or download the project files**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate animal images** (optional - images will be created automatically)
   ```bash
   python generate_images.py
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

5. **Open your browser and navigate to**
   ```
   http://localhost:5000
   ```

## Project Structure

```
web_application/
├── main.py                 # Flask application main file
├── generate_images.py      # Script to generate animal placeholder images
├── requirements.txt        # Python dependencies
├── pyproject.toml         # Project configuration
├── README.md              # This file
├── templates/
│   └── index.html         # Main HTML template
├── static/
│   └── images/            # Animal images directory
│       ├── cat.jpg
│       ├── dog.jpg
│       └── elephant.jpg
└── uploads/               # Directory for uploaded files (created automatically)
```

## How It Works

### Animal Selection
- Users can click on any of the three animal options (cat, dog, elephant)
- The selection triggers an AJAX request to the Flask backend
- The backend returns the path to the corresponding animal image
- The image is displayed in the results section

### File Upload
- Users can click the upload area or drag and drop files
- Files are sent to the Flask backend via AJAX
- The backend processes the file and returns:
  - Filename
  - File size (in bytes, KB, MB, or GB)
  - File type (MIME type)
- File information is displayed in the results section

## API Endpoints

- `GET /` - Main page
- `POST /get_animal_image` - Get animal image path
- `POST /upload_file` - Upload and process file

## Configuration

The application can be configured by modifying `main.py`:

- **File size limit**: Currently set to 16MB
- **Upload folder**: Files are saved to the `uploads/` directory
- **Port**: Application runs on port 5000 by default

## Customization

### Adding New Animals
1. Add the animal option to the HTML template
2. Add the animal image to `static/images/`
3. Update the `animal_images` dictionary in `main.py`

### Changing Styles
Modify the CSS in the `<style>` section of `index.html` to customize:
- Colors and themes
- Layout and spacing
- Animations and transitions
- Responsive breakpoints

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `main.py`: `app.run(port=5001)`

2. **Images not displaying**
   - Ensure the `static/images/` directory exists
   - Run `python generate_images.py` to create placeholder images

3. **File upload errors**
   - Check that the `uploads/` directory is writable
   - Verify file size is under 16MB

4. **Dependencies not found**
   - Run `pip install -r requirements.txt`
   - Ensure you're using Python 3.12+

## Development

### Running in Development Mode
The application runs in debug mode by default, which provides:
- Automatic reloading on code changes
- Detailed error messages
- Debug console

### Production Deployment
For production use:
- Set `debug=False` in `main.py`
- Use a production WSGI server like Gunicorn
- Configure proper security headers
- Set up HTTPS

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.
