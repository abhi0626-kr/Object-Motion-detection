# Object Detection - Motion Detection System

A real-time motion detection system built with Python and OpenCV that detects movement in camera feeds.

## Overview

This project uses background subtraction and contour detection to identify moving objects in a live video stream. It's designed to minimize false positives through noise reduction and adaptive background modeling.

## Features

- **Real-time Motion Detection**: Processes live camera feed in real-time
- **Background Subtraction**: Uses running average background modeling to adapt to changing lighting
- **Noise Reduction**: Implements erosion and dilation for cleaner detection
- **Movement Confirmation**: Requires sustained movement to reduce false positives
- **Visual Feedback**: Displays bounding boxes around detected motion
- **Intuitive Controls**: Press 'Q' to quit the application

## Requirements

- Python 3.7+
- OpenCV (cv2)
- imutils
- A connected webcam

## Installation

1. Clone this repository:
```bash
git clone https://github.com/abhi0626-kr/Object-Motion-detection.git
cd Object-Motion-detection
```

2. Install required packages:
```bash
pip install opencv-python imutils
```

## Usage

Run the motion detection system:
```bash
python object-detection.py
```

### Controls
- **Q**: Quit the application
- **Camera Feed**: Real-time display of motion detection results

## How It Works

### Algorithm Steps

1. **Capture Frame**: Read frame from webcam
2. **Preprocessing**:
   - Convert to grayscale
   - Apply Gaussian blur to reduce noise
3. **Background Subtraction**: Use running average model to compare current frame against background
4. **Thresholding**: Convert difference to binary image
5. **Morphological Operations**: Erode and dilate to clean up the image
6. **Contour Detection**: Find contours in the binary image
7. **Area Filtering**: Ignore small contours (noise)
8. **Movement Confirmation**: Only report movement if detected for multiple consecutive frames

## Configuration

Adjust these parameters in `OD.py` for different sensitivity levels:

| Parameter | Default | Purpose |
|-----------|---------|---------|
| `area` | 1000 | Minimum contour area to consider as motion (pixels²) |
| `hold_frames` | 5 | Frames to keep showing "Movement detect" after motion stops |
| `threshold` | 30 | Sensitivity for difference detection (0-255, higher = less sensitive) |
| `camera_index` | 0 | Camera device (0 = default, 1, 2... for multiple cameras) |

### Tuning Tips

- **Increase `area`**: To reduce false positives (ignore small movements)
- **Decrease `area`**: To detect smaller objects
- **Increase `threshold`**: To require larger differences before detecting motion
- **Increase `hold_frames`**: To smooth out stuttering detection
- **Adjust Gaussian blur**: Change `(21, 21)` to `(15, 15)` for more sensitivity or `(25, 25)` for less

## Example Output

```
Movement detect
Movement detect
No Movement
No Movement
Movement detect
```

## Limitations

- Requires stable camera positioning (moving camera will trigger false positives)
- Sensitive to lighting changes
- Works best with contrasting motion against background
- Requires a functioning webcam

## Future Improvements

- [ ] Multi-object tracking
- [ ] AI-based object classification (detect specific objects)
- [ ] Recording capability for detected motion
- [ ] Adjustable parameters via GUI
- [ ] Support for video file input
- [ ] Cloud integration for alerts

## Troubleshooting

### "cv2.error: OpenCV... size.width>0 && size.height>0"
- **Cause**: Camera not properly initialized or frame failed to read
- **Solution**: Check camera index (may need to use 1 or 2 instead of 0)

### Constant false positives
- **Cause**: Camera is too sensitive or lighting is unstable
- **Solution**: Increase `area` threshold or `threshold` value

### No detection at all
- **Cause**: Threshold or area settings are too strict
- **Solution**: Decrease `area` value or lower `threshold`

### Application freezes
- **Cause**: Camera access issue
- **Solution**: Close other applications using the camera; restart the script

## Project Structure

```
Object detection/
├── OD.py              # Main motion detection script
├── README.md          # This file
└── object-detection.py # Alternative implementation
```

## License

MIT License - Feel free to use this project for educational purposes

## Author

Created as part of AI/Computer Vision learning exercises

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests
- Share enhancements

## Support

For issues or questions, please create an issue in the GitHub repository.

---

**Note**: This is a learning project focused on fundamental motion detection techniques. For production use cases, consider using more sophisticated computer vision libraries or AI models.
