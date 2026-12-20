AUTISM LEARN — VERCEL DEPLOYMENT

Project files:
- app.py (Flask website)
- requirements.txt (Flask dependency)
- ee604653-7986-4743-9bb1-0fa045661c0f.png (your logo image)

IMPORTANT LOGO SETUP:
Copy your PNG logo into this same folder as app.py. Keep its exact filename:
ee604653-7986-4743-9bb1-0fa045661c0f.png

The app automatically detects that file. It also searches the public/ folder
if you prefer to keep the logo there. No Tkinter picker or local C:\ path is used.

DEPLOY:
1. Put app.py, requirements.txt, and the PNG logo in one folder.
2. Upload/push that folder to a GitHub repository.
3. In Vercel, choose Add New -> Project and import the repository.
4. Keep the project root at the folder containing app.py; click Deploy.

Vercel detects Flask from requirements.txt and the top-level variable named app.
Do not add app.run(), threading, or webbrowser startup code.
