## Overview

This `DEPLOYMENT.md` file describes how to deploy the FLAI platform on Azure.

## Prerequisites

- **VPN access**: The VM is behind a VPN. Contact ***Caleb Erickson*** to have your VPN client set up.
- **Server access**: You need your public SSH key added to the VM's authorized keys. Contact one of ***Caleb***, ***Shenglin***, or ***Margo*** to add your key.

## Step 1: Generate an SSH key (if needed)

If you do not already have an SSH key for accessing this VM, generate one (for example, named `flai_ssh_key`):

```sh
ssh-keygen -t ed25519 -f ~/.ssh/flai_ssh_key
```

Share the contents of `~/.ssh/flai_ssh_key.pub` with ***Caleb***, ***Shenglin***, or ***Margo*** so they can add it to the VM's authorized keys.

## Step 2: SSH into the VM

Once VPN and SSH access are configured, you can connect to the VM:

```sh
ssh -i <path_to_private_key> <username>@<ip>
```

For the FLAI VM5:

- **Username**: `vm-aii05`
- **IP address**: `20.83.176.95`

You can connect via a standalone terminal or via a remote window inside your IDE. The IDE remote window is generally preferred because it provides a familiar UI (including terminal and file explorer).

## Step 3: Locate the repository

On the VM, change into the platform repository directory:

```sh
cd /home/vm-aii05/FLAI_PLATFORM  # or the appropriate `FLAI_PLATFORM` path on the VM
```

## Step 4: Rebuild and restart containers

From the repository directory, rebuild and restart the containers:

```sh
docker-compose down              # or: `docker-compose down -v` to also remove volumes (will clear databases)
docker-compose up -d --build     # `-d` runs containers in the background (detached)
```

## Overall architecture (high level)

The deployment uses `nginx` as a reverse proxy to route external ports and URL paths to the appropriate backend services running in Docker containers.

To add a new service or route:

- **Update `nginx` configuration**: Add a new location or server block to route the desired path/host to the correct container.
- **Update `docker-compose` configuration**: Ensure the service is defined, exposed on the appropriate internal port, and any required networks/volumes are configured.

After making changes, and testing locally, redeploy using the commands in **Step 3**.
