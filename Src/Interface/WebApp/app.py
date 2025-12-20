from flask import Flask, render_template, request, jsonify, send_file
import os
import sys
import json
import threading
import time
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from Src.Core.Memory import Memory
from Src.Core.CPU import CPU
from Src.Core.Assembler import Assembler
from Src.Utils.Logger import logger
from Src.Utils.AIFeatures import AIFeatures

app = Flask(__name__)

# Global simulator components
memory = Memory()
cpu = CPU(memory)
assembler = Assembler()
ai_features = AIFeatures()

# Global state
current_theme = 'dark'
is_running = False
is_stepping = False
execution_thread = None

# Color themes (matching Tkinter themes)
themes = {
    'dark': {
        'bg_main': '#181c2f',
        'bg_panel': '#232946',
        'bg_code': '#121629',
        'fg_main': '#eebbc3',
        'fg_label': '#eebbc3',
        'fg_title': '#f6c177',
        'fg_desc': '#b8c1ec',
        'fg_reg': '#43d9ad',
        'fg_flag': '#ff595e',
        'btn_bg': '#f6c177',
        'btn_fg': '#181c2f',
        'btn2_bg': '#43d9ad',
        'btn2_fg': '#181c2f',
        'btn3_bg': '#eebbc3',
        'btn3_fg': '#181c2f',
        'btn_stop_bg': '#ff595e',
        'btn_stop_fg': '#fff',
        'btn_explain_bg': '#9b59b6',
        'btn_explain_fg': '#fff',
        'btn_ai_bg': '#8e44ad',
        'btn_ai_fg': '#fff',
        'status_bg': '#181c2f',
        'status_fg': '#f6c177',
        'entry_bg': '#232946',
        'entry_fg': '#eebbc3',
        'insert_bg': '#eebbc3',
        'mem_bg': '#121629',
        'mem_fg': '#eebbc3',
    },
    'light': {
        'bg_main': '#f7f7fa',
        'bg_panel': '#ffffff',
        'bg_code': '#f4f4f9',
        'fg_main': '#232946',
        'fg_label': '#232946',
        'fg_title': '#3d5a80',
        'fg_desc': '#7b8794',
        'fg_reg': '#0077b6',
        'fg_flag': '#e63946',
        'btn_bg': '#3d5a80',
        'btn_fg': '#fff',
        'btn2_bg': '#43d9ad',
        'btn2_fg': '#fff',
        'btn3_bg': '#f6c177',
        'btn3_fg': '#232946',
        'btn_stop_bg': '#e63946',
        'btn_stop_fg': '#fff',
        'btn_explain_bg': '#9b59b6',
        'btn_explain_fg': '#fff',
        'btn_ai_bg': '#8e44ad',
        'btn_ai_fg': '#fff',
        'status_bg': '#e0e1dd',
        'status_fg': '#3d5a80',
        'entry_bg': '#e0e1dd',
        'entry_fg': '#232946',
        'insert_bg': '#232946',
        'mem_bg': '#f4f4f9',
        'mem_fg': '#232946',
    }
}

def get_cpu_state():
    """Get current CPU state for JSON response"""
    return {
        'registers': {
            'A': f"{cpu.registers['A']:02X}",
            'B': f"{cpu.registers['B']:02X}",
            'C': f"{cpu.registers['C']:02X}",
            'D': f"{cpu.registers['D']:02X}",
            'E': f"{cpu.registers['E']:02X}",
            'H': f"{cpu.registers['H']:02X}",
            'L': f"{cpu.registers['L']:02X}",
            'PC': f"{cpu.registers['PC']:04X}",
            'SP': f"{cpu.registers['SP']:04X}"
        },
        'flags': {
            'S': cpu.flags['S'],
            'Z': cpu.flags['Z'],
            'AC': cpu.flags['AC'],
            'P': cpu.flags['P'],
            'C': cpu.flags['C']
        },
        'status': {
            'is_running': is_running,
            'is_stepping': is_stepping
        }
    }

def get_memory_view(start_addr=0x8000, num_bytes=256):
    """Get memory view for display"""
    memory_data = []
    for i in range(0, num_bytes, 16):
        addr = start_addr + i
        row_data = []
        for j in range(16):
            if addr + j < 0x10000:
                value = memory.read_byte(addr + j)
                row_data.append(f"{value:02X}")
            else:
                row_data.append("00")
        memory_data.append({
            'address': f"{addr:04X}",
            'values': row_data
        })
    return memory_data

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', theme=themes[current_theme], current_theme=current_theme)

@app.route('/api/assemble', methods=['POST'])
def assemble_code():
    """Assemble the provided code"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        logger.info("Starting code assembly")
        machine_code = assembler.assemble(code)
        
        # Load into memory
        memory.load_program(machine_code)
        
        logger.info(f"Assembly successful - {len(machine_code)} bytes loaded")
        return jsonify({
            'success': True,
            'message': f"Assembly successful - {len(machine_code)} bytes loaded",
            'machine_code': [f"{b:02X}" for b in machine_code]
        })
        
    except Exception as e:
        logger.error(f"Assembly failed: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/run', methods=['POST'])
def run_program():
    """Run the program"""
    global is_running, execution_thread
    
    if is_running:
        return jsonify({'success': False, 'error': 'Program already running'})
    
    is_running = True
    execution_thread = threading.Thread(target=execute_program)
    execution_thread.daemon = True
    execution_thread.start()
    
    return jsonify({'success': True, 'message': 'Program started'})

@app.route('/api/step', methods=['POST'])
def step_program():
    """Step through the program"""
    global is_stepping
    
    if is_running:
        return jsonify({'success': False, 'error': 'Program is running'})
    
    try:
        is_stepping = True
        cpu.execute_instruction()
        is_stepping = False
        
        return jsonify({
            'success': True,
            'message': 'Step executed',
            'cpu_state': get_cpu_state()
        })
        
    except Exception as e:
        is_stepping = False
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/stop', methods=['POST'])
def stop_program():
    """Stop the program"""
    global is_running
    
    is_running = False
    return jsonify({'success': True, 'message': 'Program stopped'})

@app.route('/api/reset', methods=['POST'])
def reset_cpu():
    """Reset CPU state"""
    global is_running, is_stepping
    
    is_running = False
    is_stepping = False
    
    # Reset CPU
    cpu.reset()
    
    return jsonify({
        'success': True,
        'message': 'CPU reset',
        'cpu_state': get_cpu_state()
    })

@app.route('/api/memory/write', methods=['POST'])
def write_memory():
    """Write to memory"""
    try:
        data = request.get_json()
        address = int(data.get('address', '0'), 16)
        value = int(data.get('value', '0'), 16)
        
        memory.write_byte(address, value)
        
        return jsonify({
            'success': True,
            'message': f'Memory written: {address:04X} = {value:02X}'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/memory/read', methods=['POST'])
def read_memory():
    """Read from memory"""
    try:
        data = request.get_json()
        address = int(data.get('address', '0'), 16)
        
        value = memory.read_byte(address)
        
        return jsonify({
            'success': True,
            'value': f"{value:02X}",
            'address': f"{address:04X}"
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/memory/reset', methods=['POST'])
def reset_memory():
    """Reset memory"""
    memory.reset()
    return jsonify({'success': True, 'message': 'Memory reset'})

@app.route('/api/memory/view', methods=['GET'])
def get_memory_view_api():
    """Get memory view"""
    start_addr = int(request.args.get('start', '8000'), 16)
    num_bytes = int(request.args.get('bytes', '256'))
    
    memory_data = get_memory_view(start_addr, num_bytes)
    return jsonify({'success': True, 'memory': memory_data})

@app.route('/api/state', methods=['GET'])
def get_state():
    """Get current simulator state"""
    return jsonify({
        'success': True,
        'cpu_state': get_cpu_state(),
        'memory': get_memory_view(),
        'theme': themes[current_theme],
        'current_theme': current_theme
    })

@app.route('/api/theme', methods=['POST'])
def toggle_theme():
    """Toggle theme"""
    global current_theme
    current_theme = 'light' if current_theme == 'dark' else 'dark'
    return jsonify({
        'success': True,
        'theme': themes[current_theme],
        'current_theme': current_theme
    })

@app.route('/api/ai/explain', methods=['POST'])
def explain_code():
    """AI code explanation"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        result = ai_features.explain_code(code)
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/ai/optimize', methods=['POST'])
def optimize_code():
    """AI code optimization"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        result = ai_features.optimize_code(code)
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/ai/debug', methods=['POST'])
def debug_code():
    """AI debugging assistance"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        error = data.get('error', '')
        
        result = ai_features.debug_code(code, error)
        return jsonify({'success': True, 'result': result})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/file/load', methods=['POST'])
def load_file():
    """Load assembly file"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'})
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'})
        
        if not file.filename.endswith('.asm'):
            return jsonify({'success': False, 'error': 'Please select a .asm file'})
        
        content = file.read().decode('utf-8')
        return jsonify({'success': True, 'content': content})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/file/save', methods=['POST'])
def save_file():
    """Save assembly file"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        filename = data.get('filename', 'program.asm')
        
        # Create a temporary file and send it
        temp_path = f"/tmp/{filename}"
        with open(temp_path, 'w') as f:
            f.write(content)
        
        return send_file(temp_path, as_attachment=True, download_name=filename)
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

def execute_program():
    """Execute program in background thread"""
    global is_running
    
    try:
        while is_running and not cpu.halted:
            cpu.execute_instruction()
            time.sleep(0.1)  # Small delay for UI responsiveness
    except Exception as e:
        logger.error(f"Program execution error: {str(e)}")
    finally:
        is_running = False

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 