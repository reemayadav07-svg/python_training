"""
Git Commands
"""

# ------------
# Install git software
# ------------
# https://git-scm.com/downloads
#####################

# ------------
# How to interact with git repository
# ------------
# We many options
# 1. git provide gui, we can search in start-menu
# 2. git provide command prompt: git bash , we can search in start-menu
# 3. windows command prompt
# 4. pycharm and many other IDEs
#####################

# ------------
# Step-1: Make python_training as git repository
# ------------
# C:\>cd python_training
#
# C:\python_training>git init
# Initialized empty Git repository in C:/python_training/.git/
#
# NOW, python_training will be git-repository
#####################

# ------------
# Step-2: Add all files and folders to git repository
# ------------
# C:\python_training>git add concepts programs
# C:\python_training>git commit -m "Added all files and folders to git repository"
# C:\python_training>git status
#####################

# ------------
# Step-3: Create github account
# ------------
# https://github.com/
#####################

# ------------
# Step-4: Create new repository in github
# ------------
# NEW 'python_training' repository
#####################

# ------------
# Step-5: Link local repository with github repository
# ------------
# git remote add origin https://github.com/mahadevaprabhug/python_training_17.git
#####################

# ------------
# Step-6: Push all code to github
# ------------
# git push -u origin master
#####################

# ------------
# Step-7: Pull trainer code
# ------------
# 1. create new directory some where "trainer_code"
# 2. make "trainer_code" as git-repository
#   Example:
#   C:\>cd C:\Users\mahad\Downloads\trainer_code
#   C:\Users\mahad\Downloads\trainer_code>git init
# 3. link to trainer github repository
#   git remote add origin https://github.com/mahadevaprabhug/python_training_17.git
# 4. pull the code
#       C:\Users\mahad\Downloads\trainer_code>git pull origin master
#####################