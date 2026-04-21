# dot-local-bin

A collection of cross-platform Python shell utilities designed to run in both Bash (Ubuntu) and Zsh (macOS). This repository is intended to be managed from a central location and deployed to `~/.local/bin`.

## Requirements

- **Python 3.x**: All scripts utilize the `#!/usr/bin/env python3` shebang for maximum portability across different system paths.
- **Git**: For version control and multi-machine synchronization.

## Installation

### 1. Clone the repository
Clone this repository to a persistent location on your machine (e.g., `~/projects/dot-local-bin`).

```bash
git clone [https://github.com/yourusername/dot-local-bin.git](https://github.com/yourusername/dot-local-bin.git) ~/projects/dot-local-bin


2. Configure your PATH
Ensure ~/.local/bin is included in your system's PATH variable.
For Zsh (macOS - ~/.zshrc):

Bash


export PATH="$HOME/.local/bin:$PATH"


For Bash (Ubuntu - ~/.bashrc):

Bash


if [ -d "$HOME/.local/bin" ] ; then
    PATH="$HOME/.local/bin:$PATH"
fi


3. Deploying Scripts
To make a script available, create a symbolic link from the repository to ~/.local/bin:

Bash


ln -s ~/projects/dot-local-bin/your-script.py ~/.local/bin/your-script


Creating New Utilities
When adding a new Python utility, ensure it is executable and follows the portable shebang convention:
Shebang: Use #!/usr/bin/env python3 as the first line.
Permissions: Run chmod +x your-script.py.
Portability: Avoid OS-specific library calls unless wrapped in a platform check (e.g., import platform).
Synchronization
When you make changes on one machine:
git add .
git commit -m "Update utility"
git push origin main
On your other machines, simply run:

Bash


git pull origin main


The symlinks in ~/.local/bin will automatically point to the updated logic.
