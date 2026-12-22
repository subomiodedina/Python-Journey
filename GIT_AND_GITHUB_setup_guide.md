# Git and GitHub: Complete Ubuntu Setup and Workflow Guide

A practical, beginner-friendly guide to configuring Git on Ubuntu, connecting it to a new GitHub account using SSH, preparing a project, committing changes, and publishing a repository.

**Operating system:** Ubuntu Linux  
**Version control:** Git  
**Remote hosting:** GitHub  
**Authentication:** SSH  
**Shell:** Bash

---

# Table of Contents

1. [Introduction](#1-introduction)
2. [Understanding Git and GitHub](#2-understanding-git-and-github)
3. [Inspecting Your Existing Git Configuration](#3-inspecting-your-existing-git-configuration)
4. [Removing Old Git Identity Settings](#4-removing-old-git-identity-settings)
5. [Inspecting Existing SSH Keys](#5-inspecting-existing-ssh-keys)
6. [Cleaning Up Old SSH Keys](#6-cleaning-up-old-ssh-keys)
7. [Configuring SSH for GitHub](#7-configuring-ssh-for-github)
8. [Generating a New SSH Key](#8-generating-a-new-ssh-key)
9. [Adding Your SSH Key to GitHub](#9-adding-your-ssh-key-to-github)
10. [Testing SSH Authentication](#10-testing-ssh-authentication)
11. [Configuring Your Git Identity](#11-configuring-your-git-identity)
12. [Understanding the Local Repository](#12-understanding-the-local-repository)
13. [Inspecting Branches and Repository Status](#13-inspecting-branches-and-repository-status)
14. [Understanding the Git Staging Area](#14-understanding-the-git-staging-area)
15. [Reviewing Changes Before Committing](#15-reviewing-changes-before-committing)
16. [Creating Your First Commit](#16-creating-your-first-commit)
17. [Connecting Your Local Repository to GitHub](#17-connecting-your-local-repository-to-github)
18. [Pushing Your Work to GitHub](#18-pushing-your-work-to-github)
19. [Your Everyday Git Workflow](#19-your-everyday-git-workflow)
20. [Useful Git Commands Reference](#20-useful-git-commands-reference)
21. [Important Security Practices](#21-important-security-practices)

---

# 1. Introduction

Git is an essential tool for software development. It allows developers to track changes, maintain project history, collaborate with others, and return to previous versions of their work.

GitHub provides an online platform for hosting Git repositories, collaborating with other developers, and showcasing projects.

This guide covers the process of establishing a clean Git environment on Ubuntu and connecting it to a GitHub account.

By the end, you should be able to:

- Configure Git with your preferred identity.
- Authenticate with GitHub using SSH.
- Manage SSH keys.
- Understand branches and commits.
- Stage and review changes.
- Publish a local repository to GitHub.
- Maintain a consistent development workflow.

# 2. Understanding Git and GitHub

Before using the terminal, understand the distinction between the two technologies.

**Git** is a distributed version control system. It runs locally on your computer and tracks changes to your files.

**GitHub** is an online platform that hosts Git repositories and provides additional collaboration and development features.

A useful way to think about them:

| Git | GitHub |
|---|---|
| Runs locally | Runs online |
| Tracks file changes | Hosts repositories |
| Creates commits | Stores pushed commits |
| Manages branches | Supports collaboration through branches |
| Works without internet | Requires internet access for remote operations |

You can use Git without GitHub. However, connecting the two makes it possible to back up your projects and share your work publicly or privately.

# 3. Inspecting Your Existing Git Configuration

Start by examining your current Git configuration.

```bash
git config --list --show-origin
```

### Explanation

- `git config`: Accesses Git configuration settings.
- `--list`: Displays configured settings.
- `--show-origin`: Shows where each setting comes from.

Git configuration can exist at different levels:

| Level | Scope |
|---|---|
| System | Applies to all users on the computer |
| Global | Applies to the current Linux user |
| Local | Applies only to the current repository |

For example:

```text
file:/home/username/.gitconfig user.name=Old Name
file:/home/username/.gitconfig user.email=old@email.com
file:.git/config core.repositoryformatversion=0
```

The first two settings are global. The final setting belongs to the current repository.

This distinction matters because changing global configuration does not automatically rewrite the history of existing commits.

# 4. Removing Old Git Identity Settings

If you want to replace an existing global Git identity, remove the old settings:

```bash
git config --global --unset user.name
git config --global --unset user.email
```

### Explanation

- `--global`: Targets the global configuration file.
- `--unset`: Removes the specified configuration entry.
- `user.name`: The name associated with future commits.
- `user.email`: The email address associated with future commits.

These commands do not delete repositories or commits. They only remove the global identity settings.

You can verify the result:

```bash
git config --global --list
```

Other settings, such as your default branch and preferred editor, should remain intact.

# 5. Inspecting Existing SSH Keys

SSH provides a secure method of authenticating with GitHub without repeatedly entering your GitHub password.

First, inspect your SSH directory:

```bash
ls -la ~/.ssh
```

### Explanation

- `ls`: Lists files and directories.
- `-l`: Displays detailed information.
- `-a`: Includes hidden files.
- `~/.ssh`: The SSH configuration directory in your home folder.

You might see files such as:

```text
id_ed25519
id_ed25519.pub
id_ed25519_old
id_ed25519_old.pub
config
known_hosts
```

SSH key pairs generally contain two files:

| File | Purpose |
|---|---|
| Private key | Used by your computer to authenticate |
| Public key | Shared with services such as GitHub |

The `.pub` extension identifies the public key.

**Never share your private SSH key.** Only the public key should be uploaded to GitHub.

You can also inspect the SSH configuration:

```bash
cat ~/.ssh/config
```

This file determines which SSH identity is used when connecting to particular hosts.

# 6. Cleaning Up Old SSH Keys

If you are deliberately retiring old GitHub identities and want to start with one new key, you can remove old keys.

However, first:

1. Confirm that you no longer need the old identities.
2. Back up any keys you might need elsewhere.
3. Check whether other services use those keys.
4. Remove only the specific keys you intend to retire.

For example:

```bash
rm -- ~/.ssh/id_ed25519 ~/.ssh/id_ed25519.pub
```

The `rm` command permanently removes the specified files.

The `--` separates command options from filenames, helping prevent filenames beginning with a hyphen from being interpreted as options.

If multiple old key pairs exist, remove each pair only after verifying its purpose.

You can also clear identities currently loaded into your SSH agent:

```bash
ssh-add -D
```

This unloads all identities from the running SSH agent. It does not delete the actual key files.

**Do not indiscriminately delete `known_hosts` or `authorized_keys`.** These files serve different SSH functions and are not simply old GitHub identities.

# 7. Configuring SSH for GitHub

Create or edit your SSH configuration:

```bash
nano ~/.ssh/config
```

Add:

```sshconfig
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/github_new
    IdentitiesOnly yes
    AddKeysToAgent yes
```

### Explanation

| Directive | Purpose |
|---|---|
| `Host github.com` | Defines the SSH configuration for GitHub |
| `HostName github.com` | Specifies the actual server |
| `User git` | Uses GitHub's SSH user |
| `IdentityFile` | Specifies the private key to use |
| `IdentitiesOnly yes` | Restricts SSH to the specified identity |
| `AddKeysToAgent yes` | Allows the identity to be added to the SSH agent |

Save the file and exit the editor.

If using Nano:

- `Ctrl + O` saves.
- `Enter` confirms the filename.
- `Ctrl + X` exits.

Set appropriate permissions:

```bash
chmod 600 ~/.ssh/config
```

This restricts access to the configuration file to its owner.

# 8. Generating a New SSH Key

Generate a new Ed25519 SSH key:

```bash
ssh-keygen -t ed25519 -C "your-github-email@example.com" -f ~/.ssh/github_new
```

Replace the email with the email address associated with your GitHub account.

### Explanation

- `ssh-keygen`: Generates SSH keys.
- `-t ed25519`: Selects the Ed25519 key algorithm.
- `-C`: Adds a descriptive comment to the key.
- `-f`: Specifies the output filename.

The command generates two files:

```text
~/.ssh/github_new
~/.ssh/github_new.pub
```

The first is the private key; the second is the public key.

You will be prompted to enter a passphrase.

Using a passphrase adds protection if someone gains access to your private key file.

You can correct the comment later without generating a new key:

```bash
ssh-keygen -c -f ~/.ssh/github_new -C "your-github-email@example.com"
```

This changes the key comment, not the cryptographic key itself.

# 9. Adding Your SSH Key to GitHub

GitHub needs your public key to recognise your computer.

Display the public key:

```bash
cat ~/.ssh/github_new.pub
```

Copy the entire output.

Next:

1. Sign in to GitHub.
2. Open **Settings**.
3. Navigate to **SSH and GPG keys**.
4. Select **New SSH key**.
5. Give the key a recognisable title, such as `Ubuntu Laptop`.
6. Select **Authentication Key**.
7. Paste the public key.
8. Save the key.

Your private key must remain on your computer.

Never paste the contents of `~/.ssh/github_new` into GitHub or share it with anyone.

# 10. Testing SSH Authentication

Test the connection:

```bash
ssh -T git@github.com
```

On the first connection, SSH may ask whether you trust the GitHub server's host key.

Verify the host fingerprint against GitHub's published SSH fingerprints before accepting it.

If everything is configured correctly, you should receive a response similar to:

```text
Hi your-github-username! You've successfully authenticated, but GitHub does not provide shell access.
```

This is a successful authentication message.

GitHub does not provide a normal interactive shell through this connection, so the absence of shell access is expected.

## Optional: Loading Your Key into the SSH Agent

To avoid repeatedly entering your key's passphrase, start the SSH agent and add your key:

```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/github_new
```

Check the loaded identities:

```bash
ssh-add -l
```

The SSH agent temporarily manages your unlocked keys so applications can use them without repeatedly requesting the passphrase.

# 11. Configuring Your Git Identity

Now configure the identity that Git will associate with future commits.

```bash
git config --global user.name "Your Full Name"
git config --global user.email "your-github-email@example.com"
```

For example:

```bash
git config --global user.name "Example Developer"
git config --global user.email "developer@example.com"
```

### Explanation

- `git config`: Changes Git configuration.
- `--global`: Applies the setting to all repositories belonging to your Linux user.
- `user.name`: Sets the commit author name.
- `user.email`: Sets the commit author email.

Verify:

```bash
git config --global --list
```

You should see your new identity.

**Important:** Changing your Git identity only affects future commits. Existing commits retain the author information recorded when they were created.

For contributions to appear correctly on GitHub, use an email address associated with your GitHub account or a GitHub-provided `noreply` address configured in your account.

# 12. Understanding the Local Repository

Before publishing a project, understand its local Git structure.

A Git repository contains a hidden `.git` directory.

This directory stores the repository's history, configuration, branches, and other internal information.

You can inspect whether your current directory is a Git repository using:

```bash
git status
```

If it is a repository, Git reports its current branch and working-tree state.

If it is not, Git reports that the directory is not a Git repository.

You can initialise a new repository with:

```bash
git init
```

This creates the `.git` directory and establishes a new local Git repository.

Do not run `git init` unnecessarily inside an existing repository.

# 13. Inspecting Branches and Repository Status

A branch is an independent line of development within a Git repository.

List your branches:

```bash
git branch
```

Display more information:

```bash
git branch -vv
```

The `-v` option displays the latest commit on each branch. Using it twice also displays upstream tracking information when configured.

Example:

```text
* main 1e49753 Initial commit
  development 1e49753 Initial commit
```

The asterisk indicates the currently checked-out branch.

Check your repository's status:

```bash
git status
```

This tells you:

- Which branch you are working on.
- Whether you have modified files.
- Whether files are staged.
- Whether there are untracked files.
- Whether there is anything left to commit.

# 14. Understanding the Git Staging Area

One of the most important Git concepts is the staging area.

Git generally works with three important states:

| State | Meaning |
|---|---|
| Working directory | Files you are currently editing |
| Staging area | Changes selected for the next commit |
| Repository history | Changes already saved in commits |

The staging area allows you to choose exactly which changes belong in a commit.

To stage all changes in the current directory:

```bash
git add .
```

Alternatively, stage a specific file:

```bash
git add filename.py
```

Or stage a specific directory:

```bash
git add Practice/
```

After staging, inspect the repository:

```bash
git status
```

Files listed under **Changes to be committed** are staged.

Staging does not create a commit and does not upload anything to GitHub.

## Unstaging a File

If you accidentally stage a file, remove it from the staging area without deleting the actual file:

```bash
git restore --staged filename.py
```

This is useful when you want to exclude a file from the next commit.

# 15. Reviewing Changes Before Committing

Reviewing staged changes is an important habit, particularly when working with a public repository.

### A. View a summary

```bash
git diff --cached --stat
```

Displays the number of files changed and the number of lines added or removed.

### B. View staged filenames

```bash
git diff --cached --name-only
```

Displays the filenames included in the next commit.

### C. Check whitespace problems

```bash
git diff --cached --check
```

Identifies issues such as trailing whitespace and unnecessary blank lines at the end of files.

### D. Inspect a specific file

```bash
git diff --cached -- filename.py
```

Displays the staged changes for that file.

### E. Inspect all staged changes

```bash
git diff --cached
```

Displays the complete staged difference.

This is particularly important before publishing a public repository.

Review files for:

- Passwords.
- API keys.
- Authentication tokens.
- Private information.
- Accidental files.
- Unintended code changes.

Remember that `git diff --cached --check` checks whitespace, not security. You must inspect your files for sensitive information separately.

# 16. Creating Your First Commit

Once you are satisfied with the staged changes, create a commit:

```bash
git commit -m "Add Python practice exercises and mini projects"
```

### Explanation

- `git commit`: Creates a permanent snapshot in your local repository history.
- `-m`: Supplies a commit message.
- The quoted text describes the changes included in the commit.

A commit message should briefly explain what the commit accomplishes.

Examples:

```bash
git commit -m "Add Python calculator exercise"
git commit -m "Implement basic inventory tracker"
git commit -m "Fix input validation in booking application"
```

A good commit message makes project history easier to understand.

## Verify the Commit

Check the repository:

```bash
git status
```

Ideally, you should see:

```text
On branch main
nothing to commit, working tree clean
```

Inspect your latest commit:

```bash
git log -1 --oneline
```

To view more history:

```bash
git log --oneline
```

# 17. Connecting Your Local Repository to GitHub

At this point, your work exists locally.

To publish it, you need to connect your local repository to a remote GitHub repository.

First, create a repository on GitHub.

For a straightforward first push, create an empty repository without automatically adding a README, `.gitignore`, or licence. You can add these files locally.

For this example, assume the GitHub repository is called:

```text
Python-Journey
```

And the GitHub username is:

```text
your-github-username
```

Add the remote:

```bash
git remote add origin git@github.com:your-github-username/Python-Journey.git
```

### Explanation

- `git remote`: Manages remote repositories.
- `add`: Adds a new remote.
- `origin`: The conventional nickname for the primary remote.
- The SSH address identifies the GitHub repository.

Verify the remote:

```bash
git remote -v
```

Expected output:

```text
origin  git@github.com:your-github-username/Python-Journey.git (fetch)
origin  git@github.com:your-github-username/Python-Journey.git (push)
```

You now have a connection between your local repository and GitHub.

# 18. Pushing Your Work to GitHub

The final step is uploading your local commits.

Run:

```bash
git push -u origin main
```

### Explanation

- `git push`: Uploads local commits to a remote repository.
- `-u`: Establishes an upstream tracking relationship.
- `origin`: Identifies the remote repository.
- `main`: Specifies the branch to upload.

Once the push succeeds, your commits should appear in the GitHub repository.

The `-u` option establishes a relationship between your local `main` branch and the remote `main` branch.

This makes future pushes easier.

Instead of:

```bash
git push -u origin main
```

You can normally use:

```bash
git push
```

Likewise, to retrieve updates from the remote branch:

```bash
git pull
```

If GitHub reports that the remote contains commits you do not have locally, do not immediately use `--force`. Investigate the difference and integrate the remote changes safely.

# 19. Your Everyday Git Workflow

Once everything is configured, the process becomes much simpler.

For everyday development, use this sequence:

### Step 1: Check your repository

```bash
git status
```

### Step 2: Review your changes

```bash
git diff
```

This displays unstaged modifications.

### Step 3: Stage your changes

```bash
git add .
```

### Step 4: Review staged changes

```bash
git diff --cached
```

### Step 5: Commit your work

```bash
git commit -m "Describe your changes"
```

### Step 6: Push to GitHub

```bash
git push
```

Your typical workflow is therefore:

```text
Edit files
    |
    v
git status
    |
    v
git add .
    |
    v
git diff --cached
    |
    v
git commit -m "Description"
    |
    v
git push
    |
    v
Changes published on GitHub
```

This workflow is sufficient for many individual development projects.

# 20. Useful Git Commands Reference

| Command | Purpose |
|---|---|
| `git --version` | Check installed Git version |
| `git config --list` | Display Git configuration |
| `git config --global --list` | Display global configuration |
| `git status` | Inspect repository status |
| `git init` | Initialise a repository |
| `git add .` | Stage changes |
| `git add filename.py` | Stage a specific file |
| `git restore --staged filename.py` | Unstage a file |
| `git diff` | View unstaged changes |
| `git diff --cached` | View staged changes |
| `git diff --cached --stat` | Summarise staged changes |
| `git diff --cached --check` | Check whitespace issues |
| `git commit -m "Message"` | Create a commit |
| `git log --oneline` | View commit history |
| `git branch` | List local branches |
| `git branch -vv` | Display branch details |
| `git switch branch-name` | Switch branches |
| `git remote -v` | Display remote connections |
| `git remote add origin URL` | Add a remote |
| `git push` | Upload commits |
| `git pull` | Retrieve and integrate remote changes |
| `git clone URL` | Copy a remote repository locally |

# 21. Important Security Practices

A public GitHub repository is visible to anyone. Treat everything you commit to it as potentially public information.

Follow these practices:

**1. Never publish private SSH keys.**

Only upload `.pub` files when configuring SSH authentication.

**2. Never commit credentials.**

Avoid storing passwords, API keys, tokens, and other secrets directly in source code.

**3. Use `.gitignore`.**

A `.gitignore` file tells Git which untracked files and directories to ignore.

For example:

```gitignore
.env
.venv/
__pycache__/
*.pyc
.DS_Store
```

This helps prevent accidental commits of environment files, virtual environments, Python cache files, and operating-system metadata.

A `.gitignore` does not automatically remove files that Git is already tracking.

**4. Review staged changes before committing.**

Use:

```bash
git diff --cached
```

Do not assume that everything in your project directory belongs in your next commit.

**5. Protect your SSH private key.**

Use a passphrase and appropriate file permissions.

**6. Keep your commit history meaningful.**

Commit genuine progress, improvements, fixes, and completed exercises.

Frequent commits are useful, but the quality and authenticity of your work matter more than artificially increasing your contribution count.

---

# Conclusion

You now have the foundation for a functional Git and GitHub development workflow on Ubuntu.

The important concepts to understand are:

- Git tracks changes locally.
- GitHub hosts repositories remotely.
- SSH authenticates your computer with GitHub.
- Git configuration determines the identity associated with commits.
- Staging selects the changes for your next commit.
- Commits preserve snapshots of your project.
- Pushing publishes those commits to GitHub.

You do not need to memorise every command immediately. Focus on understanding the workflow and using the commands consistently.

As your programming projects become more complex, these fundamentals will support your work with branching, collaboration, testing, deployment, and professional software development.