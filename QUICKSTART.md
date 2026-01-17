# 🚀 Quick Start Guide - Fitness Tracker

## Installation (One-Time Setup)

### Step 1: Install Dependencies
```bash
pip install streamlit pandas plotly
```

Or use the requirements file:
```bash
pip install -r requirements.txt
```

## Running the App

### Standard Method
```bash
streamlit run app.py
```

### Alternative Methods
```bash
# If streamlit command not found
python -m streamlit run app.py

# Or with python3
python3 -m streamlit run app.py

# On Windows
py -m streamlit run app.py
```

## First Time Usage

1. **Launch the app** - It will open in your browser automatically
2. **Go to "Add Entry" tab** - Log your first fitness activity
3. **Fill in the form**:
   - Date: Select today's date
   - Steps: Enter your step count
   - Workout Type: Choose from dropdown
   - Calories: Enter calories burned
   - Duration: Set workout time in minutes
4. **Click "Save Activity"** - See the success message!
5. **Check Dashboard** - View your stats and charts
6. **View Logs** - See all your entries in a table

## Pushing to GitHub

```bash
# Initialize repository
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Fitness Tracker app for CodeAlpha Task 3"

# Add your GitHub repository
git remote add origin YOUR_GITHUB_REPO_URL

# Push to main branch
git branch -M main
git push -u origin main
```

## Troubleshooting

### "Command not found" error?
- Make sure Python is installed: `python --version`
- Install Streamlit: `pip install streamlit`

### Port already in use?
```bash
streamlit run app.py --server.port 8502
```

### Database not persisting?
- Check if `fitness_tracker.db` is created in your project folder
- Make sure you have write permissions in the directory

## Features to Try

✅ Add multiple entries with different workout types
✅ Check the dashboard for visualizations
✅ Use filters in the View Logs tab
✅ Download your data as CSV
✅ Try logging activities for multiple days to see trends

## Tips

💡 **Daily Logging**: Log activities right after your workout
💡 **Variety**: Try different workout types to see distribution
💡 **Goals**: Use metrics to set and track fitness goals
💡 **Backup**: Download your data regularly as CSV

---

**Need Help?** Check the full README.md for detailed documentation.

**Happy Tracking! 💪**