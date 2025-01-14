import os
import sys
from visper import app

# Provide absolute path to directory of this Python script
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.append(SCRIPT_DIR)

# Import the Python module that provides extended functionality
from provideMainApp import App

def create_platform_action():
    """Create a consistent action with icon for the platform"""
    icon_path = os.path.join(SCRIPT_DIR, 'platform.png')
    
    return app.newAction(
        name="GJslimPlatform",
        text="GJslim Digital Twin Platform",
        toolTip="Start GJslim Digital Twin Platform for furnace optimization",
        command="from provideMainApp import App; App()",
        icon=icon_path
    )

def initActionBindings(obj):
    """Initialize keyboard shortcuts"""
    action = create_platform_action()
    if action is not None:
        # Bind to Shift+R and Shift+E
        obj.setViewerKeyAction(action, app.getKeyId('Shift+R'))
        obj.setViewerKeyAction(action, app.getKeyId('Shift+E'))

def setupMenu(mw):
    """Set up the Extensions menu"""
    try:
        myMenuName = 'GJslim Platform'  # Changed menu name to be more specific
        menuExt = mw.menu.find(name=myMenuName, type='Menu')
        
        # Create menu if it doesn't exist
        if menuExt is None:
            menuExt = mw.menu.insertMenu(myMenuName)
        elif 0 <= menuExt.getItemIndex('GJslim Digital Twin Platform'):
            print(f"{myMenuName} menu seems to contain GJslim Digital Twin Platform already.", file=sys.stderr)
            return
            
        # Add the action with icon
        action = create_platform_action()
        if action is not None:
            menuExt.insertItem(action)
                
    except Exception as e:
        print(f"setupMenu() did not succeed: {str(e)}", file=sys.stderr)

def setupToolBar(mw):
    """Set up the extension toolbar"""
    try:
        myToolbarName = 'GJslim Tools'  # Changed toolbar name to be more descriptive
        myTB = mw.find(name=myToolbarName, type='Toolbar')
        
        # Create toolbar if it doesn't exist
        if myTB is None:
            myTB = mw.newToolBar(myToolbarName)
        else:
            print(f"{myToolbarName} toolbar seems to already exist.", file=sys.stderr)
            return
        
        # Add the action with icon
        action = create_platform_action()
        if action is not None:
            myTB.insertItem(action)
            
    except Exception as e:
        print(f"setupToolBar() did not succeed: {str(e)}", file=sys.stderr)

# Main execution block
if os.path.basename(__file__) != 'startup.pm':
    # Get main window
    mw = app.getMainWindow()
    if mw is not None:
        initActionBindings(app)
        setupMenu(mw)
        setupToolBar(mw)
    else:
        print("MainWindow is not ready to be extended.", file=sys.stderr)