Set WshShell = CreateObject("WScript.Shell")

' Step 1: Run Flask app silently
WshShell.Run "cmd /c cd /d C:\Users\lenik\delhi_unsafe_app && conda activate unsafe_app && python app.py", 0, False

' Step 2: Wait 8 seconds to let Flask start
WScript.Sleep 8000

' Step 3: Open the web app in Chrome (or Edge if you prefer)
WshShell.Run "cmd /c start chrome http://127.0.0.1:5000"
