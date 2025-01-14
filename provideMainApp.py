import os
import sys
import threading
from visper import app, PmsIF
from file_utils import absCwdPath

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.append(SCRIPT_DIR)

def run_script_async(anaconda_python, py_script, data_dir):
    """Run the script in a separate thread"""
    try:
        import subprocess
        process = subprocess.Popen(
            [anaconda_python, py_script, data_dir],
            cwd=data_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=subprocess.CREATE_NEW_CONSOLE  # Windows only - creates new console window
        )
        
        def monitor_process():
            stdout, stderr = process.communicate()
            if stdout:
                print(f"Output:\n{stdout.decode()}")
            if stderr:
                print(f"Error:\n{stderr.decode()}")
        
        # Start monitoring in separate thread
        thread = threading.Thread(target=monitor_process)
        thread.daemon = True  # Make thread daemon so it doesn't block program exit
        thread.start()
        
    except Exception as e:
        app.setStatusText(f'Error executing script: {str(e)}')

def App():
    pif = PmsIF.get()
    
    # Define paths using consistent forward slashes
    data_dir = "C:/Users/hiwi_sla/Desktop/test2"
    py_script = "C:/Users/hiwi_sla/Documents/project/main.py"
    anaconda_python = "C:/Users/hiwi_sla/Anaconda3/python.exe"
    
    # Validate paths
    if not os.path.exists(data_dir):
        app.setStatusText(f'Data directory does not exist: {data_dir}')
        return
        
    if not os.path.exists(py_script):
        fallback_script = os.path.join(SCRIPT_DIR, 'main.py')
        if os.path.exists(fallback_script):
            py_script = fallback_script
        else:
            app.setStatusText(f'Python script not found: {py_script}')
            return
            
    if not os.path.exists(anaconda_python):
        app.setStatusText(f'Anaconda Python not found: {anaconda_python}')
        return
    
    # Run the script asynchronously
    run_script_async(anaconda_python, py_script, data_dir)
    app.setStatusText('Script started in background')