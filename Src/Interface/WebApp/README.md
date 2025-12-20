# 8085 Simulator Web Application

This is a Flask-based web application that provides a web interface for the Intel 8085 Microprocessor Simulator. It mirrors the functionality of the Tkinter GUI but runs in a web browser.

## Features

- **Assembly Code Editor**: Write and edit 8085 assembly code
- **Memory Editor**: Read and write to memory locations
- **CPU State Display**: Real-time display of registers and flags
- **Memory Viewer**: View memory contents in hexadecimal format
- **Program Execution**: Run, step, and stop program execution
- **File Operations**: Load and save assembly files
- **Theme Support**: Dark and light theme modes
- **AI Tools**: Integration with AI features (coming soon)

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure you're in the project root directory (where the main `run.py` is located)

## Running the Application

1. Start the Flask web server:
```bash
cd Src/Interface/WebApp
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

### Code Editor
- Enter your 8085 assembly code in the left panel
- Use the "Assemble" button to compile your code
- The assembled machine code will be loaded into memory

### Program Execution
- **Run**: Execute the program continuously
- **Step**: Execute one instruction at a time
- **Stop**: Halt program execution
- **Reset**: Reset CPU state to initial values

### Memory Operations
- **Memory Editor**: Write values to specific memory addresses
- **Memory Viewer**: View memory contents starting from a specified address
- **Reset Memory**: Clear all memory contents

### File Operations
- **Load .asm**: Load assembly code from a file
- **Save .asm**: Save current code to a file

### CPU State
The right panel displays:
- **8-bit Registers**: A, B, C, D, E, H, L
- **16-bit Registers**: PC (Program Counter), SP (Stack Pointer)
- **Status Flags**: S, Z, AC, P, C

## API Endpoints

The web application provides REST API endpoints for programmatic access:

- `GET /api/state` - Get current simulator state
- `POST /api/assemble` - Assemble code
- `POST /api/run` - Run program
- `POST /api/step` - Step program
- `POST /api/stop` - Stop program
- `POST /api/reset` - Reset CPU
- `POST /api/memory/write` - Write to memory
- `POST /api/memory/read` - Read from memory
- `POST /api/memory/reset` - Reset memory
- `GET /api/memory/view` - Get memory view
- `POST /api/theme` - Toggle theme
- `POST /api/ai/explain` - AI code explanation
- `POST /api/ai/optimize` - AI code optimization
- `POST /api/ai/debug` - AI debugging assistance
- `POST /api/file/load` - Load file
- `POST /api/file/save` - Save file

## Architecture

The web application consists of:

1. **Flask Backend** (`app.py`): Handles HTTP requests and manages simulator state
2. **HTML Template** (`templates/index.html`): User interface with JavaScript for interactivity
3. **Core Integration**: Uses the same Core modules as the Tkinter GUI

## Development

### Adding New Features
1. Add new API endpoints in `app.py`
2. Update the HTML template to include new UI elements
3. Add JavaScript functions for client-side functionality

### Styling
The application uses CSS variables for theming. Colors are defined in the Flask app and passed to the template.

### Error Handling
All API endpoints include proper error handling and return JSON responses with success/error status.

## Browser Compatibility

The web application is designed to work with modern browsers that support:
- ES6 JavaScript features
- Fetch API
- CSS Grid and Flexbox
- File API

## Security Notes

- The application runs in debug mode by default (for development)
- File uploads are restricted to .asm files
- Input validation is performed on all API endpoints

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're running from the project root directory
2. **Port Already in Use**: Change the port in `app.py` if port 5000 is occupied
3. **Memory Issues**: Large programs may require more memory allocation

### Debug Mode

The application runs in debug mode by default. For production deployment:
- Set `debug=False` in `app.py`
- Use a production WSGI server like Gunicorn
- Configure proper security headers

## License

This web application is part of the 8085 Simulator project and follows the same license terms. 