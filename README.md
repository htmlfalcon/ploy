# ploy

Terminal deployment manager for setting up and managing remote servers.

## Getting Started

### Requirements

- Python 3.13+
- macOS or Linux

### Installation

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

A virtual environment isolates your project's dependencies from the system Python, preventing conflicts with other projects. It creates a self-contained directory with its own Python installation and package cache.

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Usage

Run the application:
```bash
python3 ploy.py
```

#### Menu Navigation

- **↑/↓ or j/k**: Navigate menu options
- **Enter**: Select option
- **q**: Quit

#### Setting Up a New Server

1. Select "Setup New Server" from the menu
2. Enter the following information:
   - **Alias**: A name to identify the server (e.g., `prod-1`)
   - **Host**: IP address or domain name
   - **SSH Port**: Default is `22`
   - **Root Username**: Default is `root`
   - **Root Password**: Password for root access

3. The application will:
   - Connect to the server
   - Create a new deploy user with a strong random password
   - Add the user to the sudo/wheel group
   - Disable root SSH login
   - Save the configuration to `servers.yaml`

4. Save the generated credentials - they will only be shown once!

#### Listing Configured Servers

Select "List Servers" from the menu to view all configured servers with their:
- Alias
- Host and port
- Status
- Deploy username and password
- Creation timestamp

## About the Application

### Features

- **Interactive TUI**: Navigate with keyboard (arrow keys or j/k)
- **Server Setup**: Automatically creates secure deploy users
- **SSH Hardening**: Disables root SSH login after setup
- **Credentials Management**: Stores server configurations securely
- **Cross-Platform**: Works with Debian/Ubuntu and RHEL/CentOS/Fedora

### Configuration

Server configurations are stored in `servers.yaml` in the project directory:

```yaml
servers:
  - alias: prod-1
    host: 192.168.1.100
    port: 22
    root_user:
      username: root
      password: ********
    deploy_user:
      username: zgjjcyvt2837
      password: ********
      created_at: 2026-04-19T00:21:01+00:00
    status: configured
```

### Logging

Application logs are written to `ploy.log` with timestamps and debug information for troubleshooting.

### Security Notes

- Root passwords are stored in `servers.yaml` - keep this file secure
- Deploy user passwords are randomly generated (24 characters with mixed case, numbers, and symbols)
- Root SSH login is automatically disabled after successful setup
- Consider using SSH keys instead of passwords for production deployments

### Troubleshooting

#### "Missing packages" error
Install dependencies:
```bash
pip install -r requirements.txt
```

#### "ploy requires Python 3.13+" error
Upgrade Python:
```bash
# On macOS with Homebrew
brew install python@3.13
```

#### Curses display issues
Ensure your terminal supports curses and is at least 80x24 characters.

### License

[Your License Here]
