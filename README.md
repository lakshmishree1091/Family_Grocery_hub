#  Family Grocery & Budget Hub
A Python-based meal management system built on **Ubuntu Linux** for the BeCode Cybersecurity selection.

##  Step-by-Step Build Process (The Terminal Journey)
1. **Environment Setup**: Created a project directory and a secure virtual environment.
   ```bash
   mkdir grocery_app && cd grocery_app
   python3 -m venv venv
   source venv/bin/activate
   ```
2. **Library Installation**: Installed `streamlit` for the UI and `pandas` for data math.
   ```bash
   pip install streamlit pandas
   ```
3. **Core Development**: Built the app using `nano` for scripting and `os` for permanent storage.
4. **App Launch**: 
   ```bash
   streamlit run app.py
   ```

##  Cybersecurity Highlights
- **Principle of Least Privilege**: Used a virtual environment to isolate project dependencies.
- **Data Integrity**: Implemented persistent storage using CSV files on Linux.
- **Input Validation**: Restructured numeric inputs to prevent malicious string injections.
