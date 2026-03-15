Set-Location "C:\Users\LENOVO\Downloads\task management"

if (Test-Path "frontend\task-manager-frontend\.git") { 
    Remove-Item -Recurse -Force "frontend\task-manager-frontend\.git" 
}
if (Test-Path ".git") { 
    Remove-Item -Recurse -Force ".git" 
}

git init
git branch -M main
git remote add origin https://github.com/samashaHettiarachchi22/task_management_system.git

"node_modules/`n.venv/`n__pycache__/`n.env`nbuild/`n.DS_Store" | Out-File -Encoding UTF8 .gitignore
git add .gitignore
git commit -m "chore: setup project gitignore"

git add backend/requirements.txt
git commit -m "build: add backend dependencies"

git add backend/app/utils/database.py
git commit -m "feat(db): add database connection utility"

git add backend/app/utils/response.py
git commit -m "feat(api): add centralized response formatter"

git add backend/app/models/
git commit -m "feat(db): create task database model"

git add backend/app/services/
git commit -m "feat(api): implement task core services"

git add backend/app/controllers/
git commit -m "feat(api): add task controllers"

git add backend/app/routes/
git commit -m "feat(api): configure task endpoints"

git add backend/app/main.py
git commit -m "feat(api): initialize FastAPI application"

git add backend/tests/
git commit -m "test: add initial unit tests for tasks"

git add frontend/task-manager-frontend/package.json
git commit -m "build: initialize frontend React project"

git add frontend/task-manager-frontend/public/
git commit -m "docs: add public html and manifest assets"

git add frontend/task-manager-frontend/src/index.js frontend/task-manager-frontend/src/index.css
git commit -m "feat(ui): add react entry point and base styles"

git add frontend/task-manager-frontend/src/App.js frontend/task-manager-frontend/src/App.css
git commit -m "feat(ui): setup main app component layout"

git add frontend/task-manager-frontend/src/services/api.js
git commit -m "feat(ui): configure axios api client"

git add frontend/task-manager-frontend/src/components/atoms/
git commit -m "feat(ui): create atomic UI components (buttons, inputs)"

git add frontend/task-manager-frontend/src/components/molecules/
git commit -m "feat(ui): implement task creation form"

git add frontend/task-manager-frontend/src/components/organisms/
git commit -m "feat(ui): implement main task list and interactions"

git add frontend/task-manager-frontend/src/components/pages/
git commit -m "feat(ui): compose page with list and form"

git add .
git commit -m "chore: polish remaining project files and finalize setup"

git push -u origin main -f
