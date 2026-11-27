#!/bin/bash
# Launch Template user data for Amazon Linux 2023.
# Edit REPO_URL and REGION, then paste this into the Launch Template's "User data".
set -e
REPO_URL="https://github.com/YOUR_USERNAME/YOUR_REPO.git"
REGION="ap-south-1"

dnf install -y python3-pip git
git clone "$REPO_URL" /opt/cloudproject
cd /opt/cloudproject/app
pip3 install -r requirements.txt

cat > /etc/systemd/system/webapp.service <<SERVICE
[Unit]
Description=Elastic Web App
After=network.target

[Service]
WorkingDirectory=/opt/cloudproject/app
Environment=USE_DYNAMODB=true
Environment=TABLE_NAME=cloudproject-tasks
Environment=AWS_REGION=$REGION
ExecStart=/usr/local/bin/gunicorn -w 2 -b 0.0.0.0:80 app:app
Restart=always

[Install]
WantedBy=multi-user.target
SERVICE

systemctl daemon-reload
systemctl enable --now webapp
